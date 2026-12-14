"""Summary / operational reports."""

import json
import logging
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

from .models import CATEGORIES, PRIORITIES, PRIORITY_RANK, STATUSES

log = logging.getLogger(__name__)

STATUS_ORDER = ["Open", "In Progress", "On Hold", "Resolved", "Closed"]
PRIORITY_ORDER = sorted(PRIORITIES, key=PRIORITY_RANK.get)
STALE_DAYS = 7


class ReportGenerator:
    def __init__(self, repository):
        self.repo = repository

    # ---------- raw numbers -----------
    def summary(self):
        tickets = list(self.repo.tickets.values())
        total = len(tickets)
        by_category = Counter(t.category for t in tickets)
        by_priority = Counter(t.priority for t in tickets)
        by_status = Counter(t.status for t in tickets)

        # category x status matrix (nested dict comprehension)
        matrix = {
            cat: {st: sum(1 for t in tickets if t.category == cat and t.status == st)
                  for st in STATUS_ORDER}
            for cat in sorted(CATEGORIES) if by_category[cat]
        }

        active = [t for t in tickets if t.is_active]
        stale = sorted(
            (t for t in active if t.age_days > STALE_DAYS),
            key=lambda t: (PRIORITY_RANK[t.priority], -t.age_days),
        )
        urgent_open = [t for t in active if t.priority in {"Critical", "High"}]

        per_employee = defaultdict(int)
        for t in tickets:
            per_employee[t.employee] += 1
        top_reporters = sorted(per_employee.items(), key=lambda kv: (-kv[1], kv[0]))[:5]

        resolved = by_status["Resolved"] + by_status["Closed"]
        return {
            "generated_at": datetime.now().isoformat(timespec="seconds"),
            "total": total,
            "active": len(active),
            "resolution_rate": round(resolved / total * 100, 1) if total else 0.0,
            "by_category": {c: by_category[c] for c in sorted(CATEGORIES) if by_category[c]},
            "by_priority": {p: by_priority[p] for p in PRIORITY_ORDER},
            "by_status": {s: by_status[s] for s in STATUS_ORDER},
            "category_status_matrix": matrix,
            "urgent_active": [t.ticket_id for t in urgent_open],
            "stale_active": [(t.ticket_id, t.priority, t.age_days) for t in stale],
            "top_reporters": top_reporters,
            "load_errors": list(self.repo.errors),
        }

    # ---------- text rendering ----------
    @staticmethod
    def _bar(count, total, width=25):
        filled = round(width * count / total) if total else 0
        return "#" * filled

    def _section(self, title, counts, total):
        lines = [title, "-" * len(title)]
        for key, value in counts.items():
            pct = (value / total * 100) if total else 0
            lines.append(f"  {key:<12} {value:>4}  {pct:5.1f}%  {self._bar(value, total)}")
        return lines

    def render_text(self, data=None):
        d = data or self.summary()
        total = d["total"]
        out = [
            "=" * 64,
            "IT HELPDESK - OPERATIONAL SUMMARY REPORT",
            f"Generated: {d['generated_at']}",
            "=" * 64,
            f"Total tickets   : {total}",
            f"Active tickets  : {d['active']}",
            f"Resolution rate : {d['resolution_rate']}% (Resolved + Closed)",
            "",
        ]
        out += self._section("By Status", d["by_status"], total) + [""]
        out += self._section("By Priority", d["by_priority"], total) + [""]
        out += self._section("By Category", d["by_category"], total) + [""]

        out.append("Category x Status")
        out.append("-----------------")
        header = "  " + f"{'Category':<10}" + "".join(f"{s[:11]:>12}" for s in STATUS_ORDER)
        out.append(header)
        for cat, row in d["category_status_matrix"].items():
            out.append("  " + f"{cat:<10}" + "".join(f"{row[s]:>12}" for s in STATUS_ORDER))
        out.append("")

        out.append(f"Active High/Critical tickets ({len(d['urgent_active'])})")
        out.append("  " + (", ".join(sorted(d["urgent_active"])) or "none"))
        out.append("")
        out.append(f"Stale active tickets (> {STALE_DAYS} days old): {len(d['stale_active'])}")
        for tid, pri, age in d["stale_active"]:
            out.append(f"  {tid:<9} {pri:<9} {age} days")
        out.append("")
        out.append("Top reporters")
        for name, n in d["top_reporters"]:
            out.append(f"  {name:<18} {n}")
        if d["load_errors"]:
            out.append("")
            out.append(f"Data quality: {len(d['load_errors'])} invalid row(s) skipped on load")
            out += [f"  - {e}" for e in d["load_errors"]]
        out.append("=" * 64)
        return "\n".join(out)

    def save(self, text_path="reports/summary_report.txt", json_path=None):
        data = self.summary()
        text_path = Path(text_path)
        text_path.parent.mkdir(parents=True, exist_ok=True)
        text_path.write_text(self.render_text(data), encoding="utf-8")
        log.info("Summary report written to %s", text_path)
        if json_path:
            Path(json_path).write_text(json.dumps(data, indent=2), encoding="utf-8")
            log.info("JSON report written to %s", json_path)
        return text_path
