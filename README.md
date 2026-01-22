# Python Data Cleaner

A simple and flexible Python tool for cleaning CSV and Excel files.  
Includes support for **single-sheet and multi-sheet Excel cleaning**.

---

## Features

- Remove empty rows
- Trim column names and strings
- Drop duplicate rows
- Normalize missing values (`N/A`, `na`, `none`, empty strings)
- Works with **CSV and Excel files**
- Optional multi-sheet Excel support (each sheet saved separately)
- Command-line friendly

---

## Installation

# 1. Clone the repository:

```bash
git clone https://github.com/your-username/python-data-cleaner.git
cd python-data-cleaner
```

# 2. Install dependencies:
```bash
pip install -r requirements.txt
```
---


## Usage

# Clean a single CSV or Excel sheet:

```bash

python script_basic.py example.xlsx
python script_basic.py data.csv
```
# Clean multiple sheets in Excel:
```bash
python script_extra.py example.xlsx
```