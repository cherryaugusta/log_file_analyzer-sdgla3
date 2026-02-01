# Log File Analyzer

A production-quality Python log file analyzer designed for educational use and portfolio demonstration.  
This project showcases clean code practices, defensive programming, scalability considerations, and real-world relevance.

---

## Overview

System and application logs are critical for:

- Detecting errors and failures
- Monitoring application behavior
- Generating operational insights
- Supporting debugging and incident response

This project analyzes structured log files and produces a concise summary of log severity levels.

---

## Log Format Specification

Each log entry must follow this structure:

TIMESTAMP LEVEL MESSAGE

### Example

2025-07-01T10:00:00 ERROR Database connection failed

- `TIMESTAMP`: ISO-8601 formatted timestamp
- `LEVEL`: Log severity (e.g., INFO, WARNING, ERROR)
- `MESSAGE`: Human-readable message (free text)

Malformed or empty lines are safely ignored.

---

## Features

- Line-by-line processing for large files
- Strict input validation
- Deterministic output ordering
- Clean command-line interface
- Modular and extensible architecture
- No external dependencies

---

## Project Structure

log-file-analyzer/
│
├── log_analyzer.py
├── system.log
└── README.md

---

## Requirements

- Python 3.8 or higher
- Standard library only

---

## Usage

Run the analyzer from the command line:

```bash
python log_analyzer.py system.log
```
________________________________________
Sample Output
Log Level Summary
--------------------
ERROR: 2
INFO: 1
WARNING: 1

---

## Design Considerations
•	Uses defaultdict to simplify aggregation logic
•	Uses maxsplit=2 to preserve message integrity
•	Uses context managers for safe file handling
•	Handles malformed input without terminating execution
•	Separates concerns between analysis, reporting, and execution

---

## Extensibility Ideas
•	Export results to JSON or CSV
•	Add timestamp-based filtering
•	Add per-day or per-hour aggregation
•	Integrate with monitoring dashboards
•	Add unit tests with unittest or pytest

---

## Disclaimer
This project is provided strictly for educational and portfolio demonstration purposes.
It is not intended for use in production environments without proper testing, validation, and security review.
The author assumes no responsibility for any misuse, data loss, or operational impact resulting from the use of this code.
