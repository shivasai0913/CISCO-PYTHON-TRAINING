"""IT Helpdesk Ticket Management & Analyzer - command line interface.

Usage examples
--------------
  python main.py                              # interactive menu
  python main.py list
  python main.py filter --priority High --status Open
  python main.py search printer
  python main.py update TKT-1003 "In Progress"
  python main.py report --json
"""

import argparse
import logging
import sys

from helpdesk.exceptions import HelpdeskError
from helpdesk.logger import setup_logging
from helpdesk.models import CATEGORIES, PRIORITIES, STATUSES
from helpdesk.reports import ReportGenerator
from helpdesk.repository import TicketRepository
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DEFAULT_DATA = str(BASE_DIR / "data" / "tickets.csv")
DEFAULT_OUT  = str(BASE_DIR / "data" / "tickets_updated.csv")
REPORT_TXT   = str(BASE_DIR / "reports" / "summary_report.txt")
REPORT_JSON  = str(BASE_DIR / "reports" / "summary_report.json")

log = logging.getLogger("helpdesk.cli")

HEADER = (f"{'ID':<9} {'Employee':<16} {'Category':<9} {'Priority':<9} "
          f"{'Status':<12} {'Date':<10}  Description")


def print_tickets(tickets):
    if not tickets:
        print("  No tickets found.")
        return
    print(HEADER)
    print("-" * len(HEADER) + "-" * 30)
    for t in tickets:
        print(t.short())
    print(f"\n  {len(tickets)} ticket(s)")


def load_repo(path):
    repo = TicketRepository()
    loaded, bad = repo.load_csv(path)
    print(f"Loaded {loaded} ticket(s) from {path}"
          + (f"  ({bad} invalid row(s) skipped - see log)" if bad else ""))
    return repo


# ----------------------------------------------------------------------
# Interactive menu
# ----------------------------------------------------------------------
def ask(prompt, allowed=None, required=False):
    while True:
        value = input(prompt).strip()
        if not value and not required:
            return None
        if allowed and value.lower() not in {a.lower() for a in allowed}:
            print(f"  Please choose one of: {', '.join(sorted(allowed))}")
            continue
        if value:
            return value


def interactive(repo, out_path):
    menu = """
================ IT HELPDESK =================
 1. List all tickets
 2. Filter (priority / status / category / employee)
 3. Keyword search
 4. View ticket details
 5. Update ticket status
 6. Show summary report
 7. Save tickets + report
 8. Show load/validation errors
 0. Exit
=============================================="""
    unsaved = False
    while True:
        print(menu)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print_tickets(repo.sorted_tickets())
            elif choice == "2":
                print("(press Enter to skip a filter)")
                p = ask(f"Priority {sorted(PRIORITIES)}: ", PRIORITIES)
                s = ask(f"Status {sorted(STATUSES)}: ", STATUSES)
                c = ask(f"Category {sorted(CATEGORIES)}: ", CATEGORIES)
                e = ask("Employee name (partial ok): ")
                print_tickets(repo.filter(priority=p, status=s, category=c, employee=e))
            elif choice == "3":
                kw = ask("Keyword: ", required=True)
                print_tickets(repo.search(kw))
            elif choice == "4":
                t = repo.get(ask("Ticket ID: ", required=True))
                for k, v in t.to_dict().items():
                    print(f"  {k:<12}: {v}")
                print(f"  {'age_days':<12}: {t.age_days}")
                for when, old, new in t.history:
                    print(f"  history     : {when} {old} -> {new}")
            elif choice == "5":
                tid = ask("Ticket ID: ", required=True)
                ticket = repo.get(tid)
                print(f"  Current status: {ticket.status}")
                new = ask(f"New status {sorted(STATUSES)}: ", STATUSES, required=True)
                old, cur = repo.update_status(tid, new)
                unsaved = True
                print(f"  Updated {ticket.ticket_id}: {old} -> {cur}")
            elif choice == "6":
                print(ReportGenerator(repo).render_text())
            elif choice == "7":
                repo.save_csv(out_path)
                ReportGenerator(repo).save(REPORT_TXT, REPORT_JSON)
                unsaved = False
                print(f"  Saved tickets to {out_path} and report to {REPORT_TXT}")
            elif choice == "8":
                print("\n".join(repo.errors) or "  No validation errors.")
            elif choice == "0":
                if unsaved and (input("Unsaved changes. Save first? [y/N]: ")
                                .strip().lower() == "y"):
                    repo.save_csv(out_path)
                    ReportGenerator(repo).save(REPORT_TXT, REPORT_JSON)
                    print(f"  Saved to {out_path}")
                print("Goodbye!")
                return
            else:
                print("  Invalid option.")
        except HelpdeskError as exc:
            print(f"  Error: {exc}")


# ----------------------------------------------------------------------
# Argument parsing
# ----------------------------------------------------------------------
def build_parser():
    p = argparse.ArgumentParser(description="IT Helpdesk Ticket Management & Analyzer")
    p.add_argument("--file", default=DEFAULT_DATA, help="input ticket CSV")
    p.add_argument("--out", default=DEFAULT_OUT, help="where updated tickets are saved")
    p.add_argument("--log", default="logs/app.log", help="log file path")
    p.add_argument("-v", "--verbose", action="store_true", help="debug logging")
    sub = p.add_subparsers(dest="command")

    sub.add_parser("menu", help="interactive menu (default)")
    sub.add_parser("list", help="list all tickets")

    f = sub.add_parser("filter", help="filter tickets")
    f.add_argument("--priority", nargs="+")
    f.add_argument("--status", nargs="+")
    f.add_argument("--category", nargs="+")
    f.add_argument("--employee")
    f.add_argument("--active", action="store_true", help="only unresolved tickets")

    s = sub.add_parser("search", help="keyword search")
    s.add_argument("keyword")

    u = sub.add_parser("update", help="update ticket status and save")
    u.add_argument("ticket_ids", nargs="+", help="one or more ticket IDs")
    u.add_argument("status")

    r = sub.add_parser("report", help="print and save summary report")
    r.add_argument("--json", action="store_true", help="also write JSON report")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    setup_logging(args.log, logging.DEBUG if args.verbose else logging.INFO)
    log.info("Command: %s", args.command or "menu")

    try:
        repo = load_repo(args.file)
        cmd = args.command or "menu"

        if cmd == "menu":
            interactive(repo, args.out)
        elif cmd == "list":
            print_tickets(repo.sorted_tickets())
        elif cmd == "filter":
            print_tickets(repo.filter(args.priority, args.status, args.category,
                                      args.employee, args.active))
        elif cmd == "search":
            print_tickets(repo.search(args.keyword))
        elif cmd == "update":
            done, failed = repo.bulk_update_status(args.ticket_ids, args.status)
            for tid in done:
                print(f"  Updated {tid} -> {repo.get(tid).status}")
            for tid, err in failed:
                print(f"  Failed  {tid}: {err}")
            if done:
                repo.save_csv(args.out)
                print(f"Saved updated tickets to {args.out}")
            if failed:
                return 1
        elif cmd == "report":
            gen = ReportGenerator(repo)
            print(gen.render_text())
            path = gen.save(REPORT_TXT, REPORT_JSON if args.json else None)
            print(f"\nReport saved to {path}")
        return 0

    except HelpdeskError as exc:
        log.error("%s", exc)
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    except BrokenPipeError:            # e.g. output piped into `head `
        sys.stderr.close()
        return 0
    except KeyboardInterrupt:
        print("\nInterrupted.")
        log.warning("Interrupted by user")
        return 130
    except Exception:
        log.exception("Unexpected error")
        print("Unexpected error - see log file for details.", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
