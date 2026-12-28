# Application Monitoring & Error Reporting Tool

## Project Description

This project is a simple application monitoring and error reporting tool developed using Python.

It simulates application status monitoring, detects errors, records error messages with timestamps, and generates JSON error reports.

The main goal of this project is to understand basic application monitoring and error management concepts.

## Features

- Application status monitoring simulation
- Error detection using try-except
- Automatic error logging
- Date and time recording
- JSON-based error reports
- Automatic file path management

## Technologies Used

- Python
- JSON
- pathlib
- datetime

## Project Structure

```text
Application-Monitoring-Error-Reporting/
│
├── main.py
├── error_log.json
├── error_report.json
└── README.md
```

## How to Run

1. Clone or download the repository.
2. Open the project folder.
3. Run the following command:

```bash
python main.py
```

## Output Files

- `error_log.json`: Stores error messages and timestamps.
- `error_report.json`: Contains the application status and total error records.

## What I Learned

- Working with Python exception handling
- Creating and managing log files
- Using JSON for data storage
- Working with file paths using pathlib
- Generating automated error reports

## Note

This project uses a simulated application monitoring scenario and an intentional division-by-zero error to demonstrate error detection and reporting.