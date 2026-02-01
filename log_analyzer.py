"""
Log File Analyzer

This module provides a robust and extensible log file analyzer that:
- Validates log format
- Aggregates log levels
- Generates summary reports
- Is suitable for real-world log analysis tasks

Expected log format:
TIMESTAMP LEVEL MESSAGE
Example:
2024-07-01T10:00:00 ERROR Database connection failed
"""

from collections import defaultdict
from typing import Dict
import sys
import os


def analyze_log_file(log_file_path: str) -> Dict[str, int]:
    """
    Analyze a log file and count occurrences of each log level.

    Args:
        log_file_path (str): Absolute or relative path to the log file

    Returns:
        Dict[str, int]: Dictionary mapping log levels to their counts
    """

    # Dictionary that automatically initializes missing keys to 0
    log_level_counts = defaultdict(int)

    # Ensure the provided path exists and is a file
    if not os.path.isfile(log_file_path):
        raise FileNotFoundError(f"Log file not found: {log_file_path}")

    # Open the file using a context manager for safe resource handling
    with open(log_file_path, "r", encoding="utf-8") as file:

        # Iterate line-by-line for memory efficiency on large files
        for line_number, line in enumerate(file, start=1):

            # Remove leading/trailing whitespace and newline characters
            stripped_line = line.strip()

            # Skip empty lines
            if not stripped_line:
                continue

            # Split the line into components
            # Expected: [TIMESTAMP, LEVEL, MESSAGE...]
            parts = stripped_line.split(maxsplit=2)

            # Validate minimum required structure
            if len(parts) < 2:
                # Skip malformed lines while continuing analysis
                continue

            # Extract the log level (second field)
            log_level = parts[1]

            # Increment the count for the extracted log level
            log_level_counts[log_level] += 1

    return dict(log_level_counts)


def print_log_summary(log_counts: Dict[str, int]) -> None:
    """
    Print a formatted summary of log level counts.

    Args:
        log_counts (Dict[str, int]): Dictionary of log level counts
    """

    print("\nLog Level Summary")
    print("-" * 20)

    # Sort output alphabetically for deterministic reporting
    for level in sorted(log_counts.keys()):
        print(f"{level}: {log_counts[level]}")


def main() -> None:
    """
    Entry point for command-line execution.
    Handles argument parsing and orchestrates analysis.
    """

    # Validate command-line usage
    if len(sys.argv) != 2:
        print("Usage: python log_analyzer.py <log_file_path>")
        sys.exit(1)

    log_file_path = sys.argv[1]

    try:
        # Perform log analysis
        log_counts = analyze_log_file(log_file_path)

        # Display results
        print_log_summary(log_counts)

    except FileNotFoundError as error:
        print(f"Error: {error}")
        sys.exit(1)

    except Exception as error:
        # Catch-all safeguard for unexpected runtime issues
        print(f"Unexpected error: {error}")
        sys.exit(1)


# Execute only when run as a script, not when imported
if __name__ == "__main__":
    main()
