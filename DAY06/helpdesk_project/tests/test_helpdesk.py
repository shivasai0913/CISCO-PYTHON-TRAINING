"""Unit tests for the helpdesk application.  Run:  python -m unittest -v"""

import csv
import io
import logging
import os
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import DAY06.helpdesk_project.main as cli  # noqa: E402
from DAY06.helpdesk_project.helpdesk.exceptions import (InvalidStatusTransitionError, TicketFileError,  # noqa: E402
                                 TicketNotFoundError, TicketValidationError)
from DAY06.helpdesk_project.helpdesk.models import CSV_FIELDS, Ticket  # noqa: E402
from DAY06.helpdesk_project.helpdesk.reports import ReportGenerator  # noqa: E402
from DAY06.helpdesk_project.helpdesk.repository import TicketRepository  # noqa: E402

TODAY = date.today()


def row(**overrides):
    base = {
        "ticket_id": "TKT-1001", "employee": "ravi kumar", "category": "hardware",
        "priority": "high", "status": "open",
        "date": (TODAY - timedelta(days=2)).isoformat(),
        "description": "Laptop not working",
    }
    base.update(overrides)
    return base


def write_csv(path, rows, fields=CSV_FIELDS):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)


SAMPLE = [
    row(),
    row(ticket_id="TKT-1002", employee="Priya Sharma", category="Software",
        priority="Medium", status="In Progress", description="Office activation"),
    row(ticket_id="TKT-1003", employee="Anil Reddy", category="Network",
        priority="Critical", status="Open", description="No wifi on floor 3",
        date=(TODAY - timedelta(days=20)).isoformat()),
    row(ticket_id="TKT-1004", employee="Ravi Kumar", category="Email",
        priority="Low", status="Closed", description="Spam issue"),
]


class BaseCase(unittest.TestCase):
    def setUp(self):
        logging.disable(logging.CRITICAL)
        self.tmp = Path(tempfile.mkdtemp())
        self.csv = self.tmp / "tickets.csv"
        write_csv(self.csv, SAMPLE)
        self.repo = TicketRepository()
        self.repo.load_csv(self.csv)

    def tearDown(self):
        logging.disable(logging.NOTSET)
        shutil.rmtree(self.tmp, ignore_errors=True)


# ----------------------------------------------------------------------
class TestTicketModel(unittest.TestCase):
    def test_valid_row_is_normalised(self):
        t = Ticket.from_dict(row())
        self.assertEqual(t.employee, "Ravi Kumar")
        self.assertEqual(t.category, "Hardware")
        self.assertEqual(t.priority, "High")
        self.assertEqual(t.status, "Open")
        self.assertTrue(t.is_active)

    def test_missing_field(self):
        with self.assertRaisesRegex(TicketValidationError, "employee"):
            Ticket.from_dict(row(employee="  "), row_number=5)

    def test_invalid_values(self):
        for field, value in [("priority", "Urgent"), ("status", "Done"),
                             ("category", "Printer"), ("ticket_id", "ABC-1"),
                             ("date", "12/04/2026")]:
            with self.subTest(field=field):
                with self.assertRaises(TicketValidationError):
                    Ticket.from_dict(row(**{field: value}))

    def test_future_date_rejected(self):
        with self.assertRaisesRegex(TicketValidationError, "future"):
            Ticket.from_dict(row(date=(TODAY + timedelta(days=1)).isoformat()))

    def test_round_trip(self):
        t = Ticket.from_dict(row())
        self.assertEqual(Ticket.from_dict(t.to_dict()), t)

    def test_status_workflow(self):
        t = Ticket.from_dict(row())
        self.assertEqual(t.update_status("in progress"), "Open")
        self.assertEqual(t.status, "In Progress")
        t.update_status("Resolved")
        t.update_status("Closed")
        self.assertFalse(t.is_active)
        self.assertEqual(len(t.history), 3)

    def test_invalid_transition(self):
        t = Ticket.from_dict(row(status="Closed"))
        with self.assertRaises(InvalidStatusTransitionError):
            t.update_status("Resolved")
        with self.assertRaises(InvalidStatusTransitionError):
            t.update_status("Closed")      # same status


# ----------------------------------------------------------------------
class TestFileHandling(BaseCase):
    def test_load_counts(self):
        self.assertEqual(len(self.repo), 4)
        self.assertEqual(self.repo.errors, [])

    def test_invalid_rows_skipped(self):
        bad = SAMPLE + [row(ticket_id="TKT-2000", priority="Urgent"),
                        row(ticket_id="TKT-1001"),   # duplicate
                        row(ticket_id="TKT-2001", date="bad")]
        write_csv(self.csv, bad)
        loaded, errors = self.repo.load_csv(self.csv)
        self.assertEqual((loaded, errors), (4, 3))
        self.assertTrue(any("duplicate" in e for e in self.repo.errors))

    def test_missing_file(self):
        with self.assertRaises(TicketFileError):
            self.repo.load_csv(self.tmp / "nope.csv")

    def test_missing_column(self):
        write_csv(self.csv, [{"ticket_id": "TKT-1"}], fields=["ticket_id"])
        with self.assertRaisesRegex(TicketFileError, "missing column"):
            self.repo.load_csv(self.csv)

    def test_save_and_reload_with_backup(self):
        self.repo.update_status("TKT-1001", "Resolved")
        self.repo.save_csv(self.csv)
        self.assertTrue(self.csv.with_suffix(".csv.bak").exists())
        fresh = TicketRepository()
        fresh.load_csv(self.csv)
        self.assertEqual(fresh.get("TKT-1001").status, "Resolved")


# -----------------------------------------------------------------------
class TestSearchFilter(BaseCase):
    def ids(self, tickets):
        return {t.ticket_id for t in tickets}

    def test_filter_single(self):
        self.assertEqual(self.ids(self.repo.filter(priority="critical")), {"TKT-1003"})

    def test_filter_combined(self):
        r = self.repo.filter(status="Open", employee="ravi")
        self.assertEqual(self.ids(r), {"TKT-1001"})

    def test_filter_multi_values(self):
        r = self.repo.filter(priority=["High", "Critical"])
        self.assertEqual(self.ids(r), {"TKT-1001", "TKT-1003"})
        self.assertEqual(r[0].priority, "Critical")   # sorted by priority

    def test_filter_active_only(self):
        self.assertNotIn("TKT-1004", self.ids(self.repo.filter(active_only=True)))

    def test_no_filters_returns_all(self):
        self.assertEqual(len(self.repo.filter()), 4)

    def test_search(self):
        self.assertEqual(self.ids(self.repo.search("WIFI")), {"TKT-1003"})
        self.assertEqual(self.repo.search(""), [])

    def test_get_missing(self):
        with self.assertRaises(TicketNotFoundError):
            self.repo.get("TKT-9999")

    def test_bulk_update(self):
        done, failed = self.repo.bulk_update_status(
            ["TKT-1001", "TKT-1003", "TKT-9999"], "In Progress")
        self.assertEqual(done, ["TKT-1001", "TKT-1003"])
        self.assertEqual(failed[0][0], "TKT-9999")

    def test_next_id(self):
        self.assertEqual(self.repo.next_id(), "TKT-1005")


# ----------------------------------------------------------------------
class TestReports(BaseCase):
    def test_summary_numbers(self):
        s = ReportGenerator(self.repo).summary()
        self.assertEqual(s["total"], 4)
        self.assertEqual(s["active"], 3)
        self.assertEqual(s["resolution_rate"], 25.0)
        self.assertEqual(s["by_status"]["Open"], 2)
        self.assertEqual(s["by_priority"]["Critical"], 1)
        self.assertEqual(s["category_status_matrix"]["Network"]["Open"], 1)
        self.assertEqual([x[0] for x in s["stale_active"]], ["TKT-1003"])
        self.assertEqual(s["top_reporters"][0], ("Ravi Kumar", 2))

    def test_empty_repo(self):
        s = ReportGenerator(TicketRepository()).summary()
        self.assertEqual(s["total"], 0)
        self.assertEqual(s["resolution_rate"], 0.0)
        self.assertIn("OPERATIONAL SUMMARY", ReportGenerator(TicketRepository()).render_text())

    def test_save_files(self):
        gen = ReportGenerator(self.repo)
        txt = gen.save(self.tmp / "r.txt", self.tmp / "r.json")
        self.assertIn("By Priority", txt.read_text())
        self.assertTrue((self.tmp / "r.json").exists())


# ----------------------------------------------------------------------
class TestCLI(BaseCase):
    def setUp(self):
        super().setUp()
        logging.disable(logging.NOTSET)   # CLI tests check the log file

    def tearDown(self):
        logging.shutdown()
        super().tearDown()

    def run_cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = cli.main(["--file", str(self.csv), "--out", str(self.tmp / "out.csv"),
                             "--log", str(self.tmp / "app.log"), *args])
        return code, buf.getvalue()

    def test_filter_command(self):
        code, out = self.run_cli("filter", "--priority", "Critical")
        self.assertEqual(code, 0)
        self.assertIn("TKT-1003", out)

    def test_update_command_writes_file(self):
        code, _ = self.run_cli("update", "TKT-1001", "In Progress")
        self.assertEqual(code, 0)
        self.assertIn("In Progress", (self.tmp / "out.csv").read_text())
        self.assertIn("status changed", (self.tmp / "app.log").read_text())

    def test_update_bad_ticket_returns_error(self):
        code, out = self.run_cli("update", "TKT-9999", "Closed")
        self.assertEqual(code, 1)
        self.assertIn("not found", out)

    def test_missing_file_exit_code(self):
        os.remove(self.csv)
        code, _ = self.run_cli("list")
        self.assertEqual(code, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
