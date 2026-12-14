"""Custom exceptions for the helpdesk application."""


class HelpdeskError(Exception):
    """Base class for all helpdesk errors."""


class TicketValidationError(HelpdeskError):
    """Raised when a ticket row has missing or invalid data."""

    def __init__(self, message, row_number=None):
        self.row_number = row_number
        prefix = f"Row {row_number}: " if row_number is not None else ""
        super().__init__(prefix + message)


class TicketNotFoundError(HelpdeskError):
    """Raised when a ticket ID does not  exist."""

    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
        super().__init__(f"Ticket '{ticket_id}' not found")


class InvalidStatusTransitionError(HelpdeskError):
    """Raised when a status change is not allowed by the workflow."""

    def __init__(self, ticket_id, current, new):
        self.ticket_id = ticket_id
        self.current = current
        self.new = new
        super().__init__(
            f"Ticket '{ticket_id}': cannot move from '{current}' to '{new}'"
        )


class TicketFileError(HelpdeskError):
    """Raised when the ticket CSV file cannot be read or written."""
