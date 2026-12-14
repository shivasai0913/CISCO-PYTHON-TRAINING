# IT Helpdesk Ticket Management & Analyzer #

A lightweight command-line (CLI) application built using Python 3.9+ standard library. It loads helpdesk tickets from CSV files, validates ticket data, and allows users to filter, search, and update ticket statuses. It also generates operational summary reports in TXT and JSON formats and maintains application logs.

No external libraries or installations are required.

## Project Structure

```text
helpdesk_project/
│
├── main.py                       # CLI: interactive menu and subcommands
│
├── helpdesk/
│   ├── __init__.py
│   ├── models.py                 # Ticket class, allowed values, status workflow
│   ├── repository.py             # CSV load, validation, save, search, filter
│   ├── reports.py                # Category, priority, and status reports
│   ├── exceptions.py             # Custom exception hierarchy
│   └── logger.py                 # Logging configuration
│
├── data/
│   ├── tickets.csv               # Sample input (30 rows, 5 invalid)
│   └── tickets_updated.csv       # Output after status updates
│
├── reports/
│   ├── summary_report.txt
│   └── summary_report.json
│
├── logs/
│   └── app.log                   # Application log
│
└── tests/
    └── test_helpdesk.py          # 28 unit tests
```

## Features

- **CSV Loading:** Loads helpdesk tickets from CSV files.
- **Data Validation:** Validates required fields, ticket IDs, categories, priorities, statuses, dates, and duplicate IDs.
- **Invalid Row Handling:** Skips invalid records, logs errors, and includes data-quality information in reports.
- **Ticket Filtering:** Filters tickets by priority, status, category, employee, and active status.
- **Ticket Searching:** Searches tickets using ticket ID, employee name, and description.
- **Status Updates:** Updates individual or multiple ticket statuses.
- **Workflow Validation:** Prevents invalid status transitions.
- **Automatic Backup:** Creates a `.bak` backup before saving updated CSV data.
- **Summary Reports:** Generates operational reports in TXT and JSON formats.
- **Application Logging:** Records loading, validation, filtering, updating, saving, and error activities.
- **Unit Testing:** Includes 28 unit tests using Python's built-in `unittest` framework.

## Installation and Setup

### Prerequisites

- Python 3.9 or above
- Any code editor (VS Code recommended)
- Command Prompt or PowerShell

No third-party packages are required.

### Step 1: Navigate to the project directory

```bash
cd helpdesk_project
```

### Step 2: Run the application

```bash
python main.py
```

This launches the interactive CLI menu.

## How to Run

### 1. Interactive Menu

```bash
python main.py
```

The interactive menu allows users to perform ticket management operations.

### 2. List All Tickets

```bash
python main.py list
```

Displays all valid tickets loaded from the CSV file.

### 3. Filter Tickets

Filter by priority:

```bash
python main.py filter --priority Critical High
```

Filter by priority and active status:

```bash
python main.py filter --priority Critical High --active
```

Filter by status and category:

```bash
python main.py filter --status Open --category Network
```

Filter by employee:

```bash
python main.py filter --employee ravi
```

### 4. Search Tickets

Search tickets using a keyword:

```bash
python main.py search vpn
```

The search checks ticket IDs, employee names, and descriptions.

### 5. Update Ticket Status

Update individual or multiple ticket statuses:

```bash
python main.py update TKT-1003 TKT-1009 "In Progress"
```

Updated ticket information is saved to:

```text
data/tickets_updated.csv
```

The application validates status transitions before saving changes.

### 6. Generate Summary Reports

Generate a report using the updated CSV file:

```bash
python main.py --file data/tickets_updated.csv report
```

Generate a JSON report:

```bash
python main.py --file data/tickets_updated.csv report --json
```

Reports are stored in the `reports/` directory.

### 7. Run Unit Tests

```bash
python -m unittest -v
```

Runs all 28 unit tests and displays detailed test results.

## Global Command-Line Options

| Option | Description |
|---|---|
| `--file` | Specifies the input CSV file |
| `--out` | Specifies the output CSV file |
| `--log` | Specifies the application log path |
| `-v` | Enables debug-level logging |

### Exit Codes

| Exit Code | Meaning |
|---|---|
| `0` | Successful execution |
| `1` | One or more ticket updates failed |
| `2` | File or data error |
| `3` | Unexpected application error |

## Functional Requirements and Implementation

| Requirement | Implementation |
|---|---|
| Load and validate tickets | `TicketRepository.load_csv()` and `Ticket.from_dict()` |
| Validate ticket IDs | Checks the `TKT-<n>` format |
| Validate required fields | Checks mandatory ticket information |
| Validate categories | Checks against predefined allowed categories |
| Validate priorities | Checks against predefined priority values |
| Validate statuses | Checks against allowed ticket statuses |
| Validate dates | Checks `YYYY-MM-DD` format and prevents future dates |
| Detect duplicates | Identifies duplicate ticket IDs |
| Search tickets | `repository.search(keyword)` |
| Filter tickets | `repository.filter()` |
| Update ticket status | `Ticket.update_status()` |
| Bulk updates | `bulk_update_status()` |
| Status workflow | Uses `STATUS_TRANSITIONS` |
| Generate reports | `ReportGenerator` |
| Application logging | Python `logging` module |
| Error handling | Custom exception hierarchy |
| Unit testing | Python `unittest` framework |

## Status Workflow

The application follows a predefined ticket status workflow using `STATUS_TRANSITIONS`.

Only permitted status changes are accepted. Invalid transitions raise an `InvalidStatusTransitionError`.

For example:

- Open → In Progress
- In Progress → Resolved
- Resolved → Closed

An invalid transition, such as Closed → Resolved, is rejected.

## Summary Report

The `ReportGenerator` produces operational reports containing:

1. Total number of valid tickets.
2. Ticket counts by status.
3. Ticket counts by priority.
4. Ticket counts by category.
5. Category-wise status matrix.
6. Ticket resolution rate.
7. Active High and Critical priority tickets.
8. Stale tickets (not updated for more than 7 days).
9. Top ticket reporters.
10. Data-quality summary, including invalid rows.

Reports are generated in:

- `reports/summary_report.txt`
- `reports/summary_report.json`

## Logging

The application uses Python's built-in `logging` module.

Log information is stored in:

```text
logs/app.log
```

The log records:

- CSV loading operations.
- Invalid or skipped ticket rows.
- Ticket filtering and searching.
- Individual and bulk status updates.
- CSV saving operations.
- Validation errors and application exceptions.

## Course Skills Applied

| Python Concept | Application |
|---|---|
| OOP and Classes | `Ticket`, `TicketRepository`, `ReportGenerator` |
| Dataclasses | Ticket data model |
| Dictionaries | Ticket storage using ticket IDs |
| Lists | Filtered ticket results |
| Sets | Allowed categories, priorities, statuses |
| Dictionary Comprehensions | Category × status matrix |
| List Comprehensions | Filtering and report generation |
| `Counter` | Counting ticket statistics |
| `defaultdict` | Grouping report information |
| File Handling | CSV reading and writing |
| Exception Handling | Custom exception hierarchy |
| Logging | Application activity tracking |
| Functions and Modules | Modular project architecture |
| Unit Testing | Automated testing with `unittest` |
| OS Module | Atomic file replacement and backup handling |

## Team Allocation

This project was developed collaboratively by three participants.

| Participant | Name | Responsibilities |
|---|---|---|
| Participant 1 | **Shiva** | `models.py`, `repository.py`, data model, CSV loading, validation, searching, filtering, and `data/tickets.csv` |
| Participant 2 | **Chandana** | `reports.py`, ticket status update workflow, `bulk_update_status`, CLI menu, `exceptions.py`, and `logger.py` |
| Participant 3 | **Amulya** | `tests/test_helpdesk.py`, unit testing, integration testing, project documentation, and final verification |

### Individual Contributions

**Shiva – Data Model and Repository Management**
- Developed the ticket data model.
- Implemented CSV loading and validation.
- Implemented ticket searching and filtering.
- Managed ticket data storage.

**Chandana – Reporting and Application Workflow**
- Developed the reporting module.
- Implemented ticket status updates and workflow validation.
- Integrated CLI functionality.
- Implemented custom exceptions and logging.

**Amulya – Testing and Documentation**
- Developed unit tests.
- Performed integration testing.
- Verified application functionality.
- Prepared project documentation and demo workflow.

## Suggested Demo Flow (5 Minutes)

Follow these steps to demonstrate the application.

**Step 1: Launch the application**

```bash
python main.py
```

Show the interactive menu and explain how the application loads ticket data.

**Step 2: Demonstrate data validation**

Show the message indicating that 5 invalid rows were skipped.

Use option 8 to explain why each invalid row failed validation.

**Step 3: Demonstrate filtering**

Use option 2 to filter tickets by Critical priority and Open status.

**Step 4: Demonstrate searching**

Use option 3 to search for tickets containing the keyword `laptop`.

**Step 5: Demonstrate status updates**

Use option 5 to update:

```text
TKT-1003 → In Progress
```

Then demonstrate an invalid transition:

```text
TKT-1006 → Resolved
```

Explain why the application rejects the invalid status change.

**Step 6: Demonstrate reports**

Use option 6 to display the operational summary report.

Use option 7 to save the report and demonstrate the generated files.

**Step 7: Demonstrate output and logs**

Open:

```text
data/tickets_updated.csv
logs/app.log
reports/summary_report.txt
reports/summary_report.json
```

**Step 8: Run unit tests**

```bash
python -m unittest -v
```

Show the test execution results.

## Expected Outcome

The application provides a simple and efficient way to manage IT helpdesk tickets using Python.

It demonstrates practical applications of object-oriented programming, data structures, CSV file handling, exception handling, logging, reporting, and automated testing.

The project helps improve ticket management, maintain data quality, enforce status workflows, and generate useful operational insights.

## Technologies Used

- **Programming Language:** Python 3.9+
- **Data Storage:** CSV
- **Reporting Formats:** TXT and JSON
- **Logging:** Python Logging Module
- **Testing:** Python `unittest`
- **Libraries:** Python Standard Library

---

**Project:** IT Helpdesk Ticket Management & Analyzer

**Team Members:** Shiva Sai | Chandana | Amulya

**Project Type:** Python CLI Application
