# Databricks notebook source

dbutils.widgets.text("environment", "dev")
dbutils.widgets.text("source_path", "")

environment = dbutils.widgets.get("environment")
source_path = dbutils.widgets.get("source_path")

print(f"Environment: {environment}")
print(f"Source Path: {source_path}")