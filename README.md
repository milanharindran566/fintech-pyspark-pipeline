# Fintech Transaction Analytics Pipeline (PySpark)

## Overview
End-to-end Apache PySpark pipeline for enriching fintech transaction data.

The pipeline generates user-level analytics such as:

- previous transaction amount
- inactivity gap detection
- reactivation flags
- running spend totals
- rolling transaction averages
- transaction ranking
- high-value user classification

## Tech Stack
- Apache Spark (PySpark)
- Python
- Window Functions
- SQL-style analytics

## Project Structure
fintech-pyspark-pipeline/
├── data/
├── src/
├── run_pipeline.py
└── README.md

## How to Run

```bash
pip install -r requirements.txt
spark-submit run_pipeline.py

Author
Milan Harindran


