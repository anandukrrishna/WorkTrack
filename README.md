# WorkTrack

A simple command-line app to create, track, update, filter and close work orders.
Built with plain Python as a beginner learning project.

## Objectives

- Practise functions, lists, dictionaries, loops and conditions.
- Practise reading and writing JSON files.
- Practise input validation and `try-except`.
- Practise splitting code into small modules.
- Practise writing tests with pytest.

## Features

- Create a work order (ID, title, description, status, priority, due date)
- List all work orders
- Update a work order (leave a field empty to keep the old value)
- Filter by status (`open`, `in_progress`, `closed`) or priority (`low`, `medium`, `high`)
- Close a work order
- Analytics: totals, counts by status and priority, overdue orders, duplicate IDs
- Data is saved in a JSON file, so it is still there after you restart

## Technologies

Python 3.12+, the built-in `json`, `datetime` and `pathlib` modules, pytest.

## Folder Structure

```
WorkTrack/
├── main.py          menu and user input
├── models.py        creates a work-order dictionary
├── operations.py    add, find, update, close, filter
├── storage.py       save and load JSON
├── validation.py    checks user input
├── analytics.py     counts, overdue orders, duplicate IDs
├── data/
│   └── work_orders.json
├── problems/        10 practice problems + README
├── tests/           pytest tests
├── pytest.ini       tells pytest where the tests are
├── requirements.txt
└── .gitignore
```

## Setup (Windows PowerShell)

Python 3.12 or newer is needed. Check with `python --version`.

```powershell
# 1. Create a virtual environment
python -m venv venv

# 2. Activate it
venv\Scripts\Activate.ps1

# 3. Install the dependencies
pip install -r requirements.txt
```

If PowerShell blocks the activate script, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Run the App

```powershell
python main.py
```

## Run the Tests

```powershell
python -m pytest
```

## Example Usage

```
===== WorkTrack =====
1. Create work order
2. List work orders
3. Update work order
4. Filter work orders
5. Close work order
6. Analytics
0. Exit
Choose an option: 1

--- Create Work Order ---
ID (for example 101): 101
Title: Fix login issue
Description (optional): Investigate login failure
Status - open/in_progress/closed (Enter = open):
Priority - low/medium/high (Enter = medium): high
Due date YYYY-MM-DD (optional): 2026-12-10
Success: work order 101 created.
```

## Where Is the Data Stored?

In `data/work_orders.json`. The file is a JSON list; each item is one work order:

```json
[
  {
    "id": 101,
    "title": "Fix login issue",
    "description": "Investigate login failure",
    "status": "open",
    "priority": "high",
    "due_date": "2026-12-10"
  }
]
```

The app creates the `data` folder and the file automatically if they are missing.
The tests use temporary folders, so they never change your real data.
