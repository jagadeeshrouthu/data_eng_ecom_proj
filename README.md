# E-Commerce Data Engineering Project | Azure Databricks

## Project Overview

This project focuses on building an end-to-end E-Commerce data pipeline using Azure Databricks, PySpark, Python, Spark SQL, and Delta Lake.

The main objective is to ingest raw E-Commerce data, perform data cleaning and transformations, and prepare business-ready data for analytics and reporting using Medallion Architecture.

## Architecture

This project follows three layers of Medallion Architecture:

## 1. Bronze Layer – Data Ingestion
- Loaded raw CSV files into Azure Databricks.
- Ingested Products, Brands, Categories, Customers, and Calendar datasets.
- Defined schemas for each dataset.
- Added ingestion timestamps and source file information.
- Stored data in Delta tables.
- Archived processed source files.

## 2. Silver Layer – Data Cleaning
- Removed duplicate records.
- Handled NULL values.
- Corrected spelling mistakes.
- Removed unwanted special characters.
- Converted columns into appropriate data types.
- Standardized brand and category codes.

## 3. Gold Layer – Data Transformation
- Joined Products, Brands, and Categories tables.
- Created customer geographical regions based on country and state.
- Created Calendar dimension with date ID, month name, and weekend flag.
- Stored final transformed data in Delta tables for analytics.

## Technologies Used
- Azure Databricks
- PySpark
- Python
- Spark SQL
- Delta Lake
- Unity Catalog

## Project Structure

E-Commerce-Data-Engineering/
│
├── setup_catalog.py
├── 1_dim_bronze.py
├── 2_dim_silver.py
├── 3_dim_gold.py
└── README.md

## Key Skills 
- Data Ingestion
- ETL Pipeline Development
- Medallion Architecture
- Data Cleaning and Transformation
- PySpark DataFrame Operations
- SQL Joins
- Delta Lake Tables
- Data Quality Management

## Project Outcome

Successfully developed an end-to-end E-Commerce data pipeline that transforms raw CSV data into clean, structured, and business-ready datasets for analytics and reporting.
