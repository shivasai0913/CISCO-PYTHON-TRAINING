"""Ticket data model and validation rules."""

from dataclasses import dataclass, field
from datetime import date, datetime

from .exceptions import TicketValidationError, InvalidStatusTransitionError

# ---- Allowed values (sets give O(1) membership checks) ----
PRIORITIES = {"Low", "Medium", "High", "Critical"}
STATUSES = {"Open", "In Progress", "On Hold", "Resolved", "Closed"}
CATEGORIES = {"Hardware", "Software", "Network", "Access", "Email", "Other"}

# Ordering used when sorting / reporting by priority
PRIORITY_RANK = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}

# Status workflow: current status -> statuses it may move to
STATUS_TRANSITIONS = {
    "Open": {"In Progress", "On Hold", "Resolved", "Closed"},
    "In Progress": {"On Hold", "Resolved", "Open"},
    "On Hold": {"In Progress", "Open", "Closed"},
    "Resolved": {"Closed", "Open"},   # reopen allowed
    "Closed": {"Open"},               # reopen allowed
}

DATE_FORMAT = "%Y-%m-%d"
CSV_FIELDS = ["ticket_id", "employee", "category", "priority",
              "status", "date", "description"]


def _normalise_choice(value, allowed, field_name, row_number):
    """Match value case-insensitively against an allowed set."""
    cleaned = (value or "").strip()
    lookup = {a.lower(): a for a in allowed}
    if cleaned.lower() not in lookup:
        raise TicketValidationError(
            f"invalid {field_name} '{cleaned}' (allowed: {', '.join(sorted(allowed))})",
            row_number,
        )
    return lookup[cleaned.lower()]


@dataclass
class Ticket:
    ticket_id: str
    employee: str
    category: str
    priority: str
    status: str
    date: date
    description: str
    history: list = field(default_factory=list, repr=False, compare=False)

    # ---------- construction ----------
    @classmethod
    def from_dict(cls, row, row_number=None):
        """Build a validated Ticket from a CSV row dict."""
        if row is None:
            raise TicketValidationError("empty row", row_number)

        missing = [f for f in CSV_FIELDS if not (row.get(f) or "").strip()]
        if missing:
            raise TicketValidationError(
                f"missing required field(s): {', '.join(missing)}", row_number
            )

        ticket_id = row["ticket_id"].strip().upper()
        if not ticket_id.startswith("TKT-") or not ticket_id[4:].isdigit():
            raise TicketValidationError(
                f"invalid ticket_id '{ticket_id}' (expected format TKT-<number>)",
                row_number,
            )

        try:
            ticket_date = datetime.strptime(row["date"].strip(), DATE_FORMAT).date()
        except ValueError:
            raise TicketValidationError(
                f"invalid date '{row['date'].strip()}' (expected YYYY-MM-DD)",
                row_number,
            ) from None
        if ticket_date > date.today():
            raise TicketValidationError(
                f"date '{ticket_date}' is in the future", row_number
            )

        return cls(
            ticket_id=ticket_id,
            employee=row["employee"].strip().title(),
            category=_normalise_choice(row["category"], CATEGORIES, "category", row_number),
            priority=_normalise_choice(row["priority"], PRIORITIES, "priority", row_number),
            status=_normalise_choice(row["status"], STATUSES, "status", row_number),
            date=ticket_date,
            description=row["description"].strip(),
        )

    def to_dict(self):
        """Serialise back to a CSV-ready dict."""
        return {
            "ticket_id": self.ticket_id,
            "employee": self.employee,
            "category": self.category,
            "priority": self.priority,
            "status": self.status,
            "date": self.date.strftime(DATE_FORMAT),
            "description": self.description,
        }

    # ---------- behaviour -----------
    @property
    def is_active(self):
        return self.status not in {"Resolved", "Closed"}

    @property
    def age_days(self):
        return (date.today() - self.date).days

    def can_transition_to(self, new_status):
        return new_status in STATUS_TRANSITIONS.get(self.status, set())

    def update_status(self, new_status):
        """Change status following the workflow; returns the old status."""
        new_status = _normalise_choice(new_status, STATUSES, "status", None)
        if new_status == self.status:
            raise InvalidStatusTransitionError(self.ticket_id, self.status, new_status)
        if not self.can_transition_to(new_status):
            raise InvalidStatusTransitionError(self.ticket_id, self.status, new_status)
        old = self.status
        self.status = new_status
        self.history.append((datetime.now().isoformat(timespec="seconds"), old, new_status))
        return old

    def short(self):
        desc = self.description if len(self.description) <= 40 else self.description[:37] + "..."
        return (f"{self.ticket_id:<9} {self.employee:<16} {self.category:<9} "
                f"{self.priority:<9} {self.status:<12} {self.date}  {desc}")
