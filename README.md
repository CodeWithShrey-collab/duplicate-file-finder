# Duplicate File Finder

A simple Python project that scans a folder, compares files using SHA-256 hashing, and shows duplicate file groups.

This is a practical filesystem utility project that demonstrates file handling, recursion, hashing, and clean command-line usage.

## Features

- Scans a folder recursively
- Detects duplicate files based on file content
- Uses SHA-256 hashing for reliable matching
- Prints duplicates in grouped output
- Skips unreadable files instead of crashing

## How It Works

The script walks through every file inside the selected folder, generates a SHA-256 hash for each file, and stores files with the same hash together. If more than one file has the same hash, they are reported as duplicates.

## Usage

```bash
python duplicate_finder.py path/to/folder
```

Example:

```bash
python duplicate_finder.py C:\Users\YourName\Downloads
```

## Example Output

```text
Duplicate files found:

Group 1:
  Downloads\photo1.jpg
  Backup\photo1.jpg
```

## Project Structure

```text
duplicate-file-finder/
|-- duplicate_finder.py
|-- README.md
```

## Why This Project Is Useful

- Helps clean up storage by finding repeated files
- Shows a real-world use of hashing
- Makes a solid intermediate Python portfolio project
