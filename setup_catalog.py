# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS ecom_project;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC USE catalog ecom_project;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS ecom_project.bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS ecom_project.silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS ecom_project.gold;

# COMMAND ----------

# MAGIC %sql
# MAGIC SHOW DATABASES FROM ecom_project;

# COMMAND ----------

# %sql
# DROP CATALOG IF EXISTS ecommerce CASCADE;