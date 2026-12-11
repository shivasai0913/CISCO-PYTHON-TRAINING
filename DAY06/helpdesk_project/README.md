# IT Helpdesk Ticket Management & Analyzer

A lightweight command-line (CLI) application. It loads helpdesk tickets from CSV and validates them. You can filter, search and update ticket status, and it produces an operational summary report and an application log.
Pure Python 3.9+ standard library: nothing to install.

## Project structure

```
helpdesk_project/
├── main.py                  # CLI: interactive menu + sub-commands
├── helpdesk/
│   ├── models.py            # Ticket class, allowed values (sets), status workflow
│   ├── repository.py        # CSV load/validate/save, search, filter, status updates
│   ├── reports.py           # Category / priority / status summary report
│   ├── exceptions.py        # Custom exception hierarchy
│   └── logger.py            # Logging setup (file + optional console)
├── data/
│   ├── tickets.csv          # Sample input (30 rows; 5 deliberately invalid)
│   └── tickets_updated.csv  # Output after status updates
├── reports/summary_report.txt / .json
├── logs/app.log
└── tests/test_helpdesk.py   # 28 unit tests (unittest)
```

## How to run

```bash
python main.py                                   # interactive menu (best for the demo)
python main.py list
python main.py filter --priority Critical High --active
python main.py filter --status Open --category Network
python main.py filter --employee ravi
python main.py search vpn
python main.py update TKT-1003 TKT-1009 "In Progress"   # saves data/tickets_updated.csv
python main.py --file data/tickets_updated.csv report --json
python -m unittest -v                            # run tests
```

Global options: `--file` (input CSV), `--out` (output CSV), `--log` (log path), `-v` (debug logging).
Exit codes: 0 = ok, 1 = some updates failed, 2 = file/data error, 3 = unexpected error.

## Functional requirements → where they are implemented

| Requirement | Implementation |
|---|---|
| Load & validate tickets | `TicketRepository.load_csv` + `Ticket.from_dict`. Checks required fields, ID format `TKT-<n>`, allowed category/priority/status, `YYYY-MM-DD` dates (not in the future) and duplicate IDs. Invalid rows are skipped, logged and listed in the report |
| Search / filter | `repository.filter(priority, status, category, employee, active_only)` matches case-insensitively and accepts multiple values. `repository.search(keyword)` searches across ID, employee and description |
| Update status | `Ticket.update_status` enforces a workflow (`STATUS_TRANSITIONS`, e.g. Closed → Resolved is rejected). The repository also supports bulk updates. The CSV is saved atomically with a `.bak` backup |
| Summary report | `ReportGenerator`: counts by status, priority and category; category × status matrix; resolution rate; active High/Critical tickets; stale tickets (> 7 days); top reporters; data-quality section. Written to `.txt` and `.json` |

## Course skills applied

- **OOP / classes**: `Ticket` (dataclass), `TicketRepository`, `ReportGenerator`, custom exception classes
- **Dictionaries**: tickets stored by ID for O(1) lookup, the status-transition map, `Counter` and `defaultdict` in reports
- **Lists / sets**: allowed values as sets, filter results as lists, set-based multi-value filters
- **File handling**: `csv.DictReader` / `DictWriter`, atomic write (temp file + `os.replace`), backup copy
- **Comprehensions**: filter, the nested dict comprehension for the matrix, report sections
- **Exceptions**: `HelpdeskError` → `TicketValidationError`, `TicketNotFoundError`, `InvalidStatusTransitionError`, `TicketFileError`
- **Logging**: every load, skipped row, filter, update, save and error goes to `logs/app.log`

##Team allocation
Participant	Name	Responsibilities
Participant 1	Shiva	models.py, repository.py (data model, CSV file handling, validation, search/filter), data/tickets.csv
Participant 2	Chandana	reports.py, status update workflow (update_status, bulk_update_status), CLI menu, exceptions.py, logger.py
Participant 3	Amulya	tests/test_helpdesk.py (unit testing), integration testing, validation of all modules, project documentation and demo preparation


## Suggested demo flow (about 5 min)

1. `python main.py`: point out the "5 invalid rows skipped" message, then option 8 to show why each row failed
2. Option 2: filter Critical + Open. Option 3: search "laptop"
3. Option 5: move TKT-1003 to In Progress, then try an illegal move (TKT-1006 Closed → Resolved) to show the error
4. Option 6: show the report. Option 7: save. Open `data/tickets_updated.csv` and `logs/app.log`
5. `python -m unittest -v`: all 28 tests pass
