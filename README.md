# Python-Day-184-File-Integrity-Monitor
# Python Day 184 – File Integrity Monitoring System

## Project Description
A Python application that monitors files using SHA-256 hashes and detects whether files have been added, deleted, or modified.

## Features
- Generate a baseline of file hashes.
- Detect modified files.
- Detect deleted files.
- Detect newly added files.
- Store baseline data in JSON format.

## Project Files
- `integrity_monitor.py` – Main application.
- `monitored_files/` – Folder containing monitored files.
- `file_hashes.json` – Generated hash database.

## Requirements
- Python 3.x
- No external libraries required.

## How to Run
```bash
python integrity_monitor.py
```

## Concepts Used
SHA-256, Hashing, JSON, File Handling, Directory Traversal, Sets, and Exception-Free File Processing.

## Learning Outcome
Understand how file integrity can be monitored using cryptographic hashes.

## Note
This is an educational tool. The JSON baseline is not protected against tampering, so it should not be treated as a secure production monitoring solution.
