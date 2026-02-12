# Week 1 – Data Engineering ETL Pipeline

## Objective
Build an ETL pipeline to extract, transform, and load clickstream, transaction, and currency exchange data into Google Cloud Storage.

## Data Sources
- clickstream.csv (~200k rows)
- transactions.csv (~100k rows)
- ExchangeRate API (live currency rates)

## Dataset Exploration

### Clickstream Dataset
- Contains user website activity logs
- Columns include user/session info, page visited, timestamp, device
- Duplicate records were removed
- Some optional fields contained missing values

### Transactions Dataset
- Contains customer purchase records
- Columns include transaction_id, amount, currency, timestamp
- Transactions exist in multiple currencies (USD, INR, EUR, GBP)
- Duplicate records removed
- Some missing values observed

## Transformations Performed
- Standardized column names to lowercase
- Converted timestamps to UTC format
- Removed duplicate records
- Processed clickstream data in chunks (50,000 rows)
- Converted transaction amounts to USD using ExchangeRate API
- Stored cleaned data partitioned by ingest date

## Tools Used
Python, Pandas, Google Cloud Storage, ExchangeRate API

## Architecture Diagram
![Architecture](architecturefinal.png)

## Output Location
Data stored in GCS bucket in folders:

clickstream/ingest_date=YYYY-MM-DD/  
transactions/ingest_date=YYYY-MM-DD/

## bucket image
![BUCKET](bucket.png)

## clickstream_cleaned_csv
![CLICKSTREAM](CLICKSTREAM_CLEANED.png)

## transactions_cleaned_csv
![TRANSACTION](TRANSACTION_CLEAN.png)



