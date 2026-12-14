"""Ticket storage: CSV loading/saving plus search and filter operations."""

import csv
import logging
import os
import shutil
from pathlib import Path

from .exceptions import (TicketFileError, TicketNotFoundError,
                         TicketValidationError)
from .models import CSV_FIELDS, PRIORITY_RANK, Ticket

log = logging.getLogger(__name__)


class TicketRepository:
    """Holds tickets in a dict keyed by ticket ID for O(1) lookup."""

    def __init__(self):
        self.tickets = {}          # ticket_id -> Ticket
        self.errors = []           # validation messages from last load
        self.source_path = None

    # -------------------------------------------------------------------
    # File handling
    # ------------------------------------------------------------------
    def load_csv(self, path):
        """Load and validate tickets. Invalid rows are skipped and recorded.

        Returns (loaded_count, error_count).
        """
        path = Path(path)
        if not path.exists():
            log.error("Ticket file not found: %s", path)
            raise TicketFileError(f"File not found: {path}")

        self.tickets.clear()
        self.errors.clear()
        self.source_path = path

        try:
            with path.open(newline="", encoding="utf-8-sig") as fh:
                reader = csv.DictReader(fh)
                header = [h.strip().lower() for h in (reader.fieldnames or [])]
                missing_cols = set(CSV_FIELDS) - set(header)
                if missing_cols:
                    raise TicketFileError(
                        f"CSV header missing column(s): {', '.join(sorted(missing_cols))}"
                    )
                reader.fieldnames = header

                # row 1 is the header, so data starts at row 2
                for row_number, row in enumerate(reader, start=2):
                    if not any((v or "").strip() for v in row.values() if isinstance(v, str)):
                        continue  # ignore blank lines
                    try:
                        ticket = Ticket.from_dict(row, row_number)
                        if ticket.ticket_id in self.tickets:
                            raise TicketValidationError(
                                f"duplicate ticket_id '{ticket.ticket_id}'", row_number
                            )
                        self.tickets[ticket.ticket_id] = ticket
                    except TicketValidationError as exc:
                        self.errors.append(str(exc))
                        log.warning("Skipped invalid ticket - %s", exc)
        except (OSError, csv.Error, UnicodeDecodeError) as exc:
            log.exception("Failed reading %s", path)
            raise TicketFileError(f"Could not read {path}: {exc}") from exc

        log.info("Loaded %d tickets from %s (%d invalid rows skipped)",
                 len(self.tickets), path, len(self.errors))
        return len(self.tickets), len(self.errors)

    def save_csv(self, path=None, backup=True):
        """Write tickets to CSV atomically (temp file + rename).

        A .bak copy of the previous file is kept when backup=True.
        """
        path = Path(path or self.source_path)
        if path is None:
            raise TicketFileError("No output path given")
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(path.suffix + ".tmp")
        try:
            if backup and path.exists():
                shutil.copy2(path, path.with_suffix(path.suffix + ".bak"))
            with tmp.open("w", newline="", encoding="utf-8") as fh:
                writer = csv.DictWriter(fh, fieldnames=CSV_FIELDS)
                writer.writeheader()
                writer.writerows(t.to_dict() for t in self.sorted_tickets())
            os.replace(tmp, path)
        except OSError as exc:
            log.exception("Failed writing %s", path)
            if tmp.exists():
                tmp.unlink()
            raise TicketFileError(f"Could not write {path}: {exc}") from exc
        log.info("Saved %d tickets to %s", len(self.tickets), path)
        return path

    # ------------------------------------------------------------------
    # Lookup
    # ------------------------------------------------------------------
    def get(self, ticket_id):
        key = (ticket_id or "").strip().upper()
        try:
            return self.tickets[key]
        except KeyError:
            raise TicketNotFoundError(key) from None

    def add(self, ticket):
        if ticket.ticket_id in self.tickets:
            raise TicketValidationError(f"duplicate ticket_id '{ticket.ticket_id}'")
        self.tickets[ticket.ticket_id] = ticket
        log.info("Added ticket %s", ticket.ticket_id)

    def next_id(self):
        numbers = [int(tid[4:]) for tid in self.tickets]
        return f"TKT-{(max(numbers, default=1000) + 1)}"

    def sorted_tickets(self, tickets=None):
        tickets = self.tickets.values() if tickets is None else tickets
        return sorted(tickets, key=lambda t: int(t.ticket_id[4:]))

    # ------------------------------------------------------------------
    # Search / filter
    # ------------------------------------------------------------------
    def filter(self, priority=None, status=None, category=None,
               employee=None, active_only=False):
        """Return tickets matching ALL given criteria (case-insensitive).

        priority/status/category accept a single value or a list of values.
        employee does a partial name match.
        """
        def as_set(value):
            if value is None:
                return None
            values = [value] if isinstance(value, str) else value
            return {v.strip().lower() for v in values if v and v.strip()} or None

        priorities, statuses, categories = as_set(priority), as_set(status), as_set(category)
        emp = employee.strip().lower() if employee else None

        results = [
            t for t in self.tickets.values()
            if (priorities is None or t.priority.lower() in priorities)
            and (statuses is None or t.status.lower() in statuses)
            and (categories is None or t.category.lower() in categories)
            and (emp is None or emp in t.employee.lower())
            and (not active_only or t.is_active)
        ]
        log.info("Filter priority=%s status=%s category=%s employee=%s -> %d result(s)",
                 priority, status, category, employee, len(results))
        return sorted(results, key=lambda t: (PRIORITY_RANK[t.priority], t.date))

    def search(self, keyword):
        """Free-text search across ID, employee and description."""
        kw = (keyword or "").strip().lower()
        if not kw:
            return []
        results = [
            t for t in self.tickets.values()
            if kw in t.ticket_id.lower()
            or kw in t.employee.lower()
            or kw in t.description.lower()
        ]
        log.info("Search '%s' -> %d result(s)", keyword, len(results))
        return self.sorted_tickets(results)

    # ------------------------------------------------------------------
    # Update workflow
    # ------------------------------------------------------------------
    def update_status(self, ticket_id, new_status):
        ticket = self.get(ticket_id)
        try:
            old = ticket.update_status(new_status)
        except Exception as exc:
            log.warning("Status update rejected for %s: %s", ticket.ticket_id, exc)
            raise
        log.info("Ticket %s status changed: %s -> %s", ticket.ticket_id, old, ticket.status)
        return old, ticket.status

    def bulk_update_status(self, ticket_ids, new_status):
        """Update many tickets; returns (successes, failures) lists."""
        done, failed = [], []
        for tid in ticket_ids:
            try:
                self.update_status(tid, new_status)
                done.append(tid.upper())
            except Exception as exc:   # collect and continue
                failed.append((tid.upper(), str(exc)))
        return done, failed

    # ------------------------------------------------------------------
    @property
    def employees(self):
        return sorted({t.employee for t in self.tickets.values()})

    def __len__(self):
        return len(self.tickets)
