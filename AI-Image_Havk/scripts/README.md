# Scripts

This directory contains utility scripts for the AI-Driven Image-to-Item Master Data Tool.

## Available Scripts

### `init_db.py`

Initializes the database with sample data for demonstration purposes.

**Usage:**

```bash
python scripts/init_db.py
```

**Prerequisites:**
- Backend dependencies installed (`pip install -r backend/requirements.txt`)
- PostgreSQL database running and accessible
- Environment variables set (copy `.env.example` to `.env` and configure)

**What it does:**
1. Creates the database tables if they don't exist
2. Inserts sample product records into the products table
3. Skips insertion if a product with the same barcode already exists

**Sample Data Includes:**
- Coca-Cola Original Taste (Beverages)
- Cadbury Dairy Milk Chocolate Bar (Food)
- Ariel Washing Powder (Personal Care)

## Adding New Scripts

To add new utility scripts:
1. Create a new Python file in this directory
2. Add a shebang line (`#!/usr/bin/env python3`) if it's executable
3. Document the usage in this README.md
4. Ensure the script handles errors gracefully and provides informative output