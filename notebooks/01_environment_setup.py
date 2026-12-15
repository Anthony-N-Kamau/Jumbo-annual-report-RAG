# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %md
# MAGIC # 01 - Environment Setup
# MAGIC
# MAGIC Initialise and inspect the Databricks environment for the Jumbo RAG project.

# COMMAND ----------

# MAGIC %pip install pymupdf sentence-transformers openai PyYAML

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

# Import standard Python libraries
import os
import sys
import platform
from pathlib import Path
from importlib import metadata, util

# COMMAND ----------

# Define project configuration
PROJECT_NAME = "Jumbo Annual Report RAG"

PDF_PATH = (
    "/Volumes/jumbo_intelligence/knowledge/raw/"
    "Jumbo_annual_report_2025.pdf"
)

PROJECT_CONFIG = {
    "project_name": PROJECT_NAME,
    "pdf_path": PDF_PATH,
    "source_language": "Dutch",
    "supported_languages": ["Dutch", "English"],
}

# COMMAND ----------

# Display environment information
def inspect_environment():
    """Return basic Python and Databricks environment information."""

    return {
        "python_version": sys.version.split()[0],
        "operating_system": platform.platform(),
        "databricks_runtime": os.getenv(
            "DATABRICKS_RUNTIME_VERSION", "Not detected"
        ),
    }


environment = inspect_environment()

for key, value in environment.items():
    print(f"{key}: {value}")

# COMMAND ----------

# Verify Spark availability
def check_spark():
    """Check that the Databricks Spark session is available."""

    spark_session = globals().get("spark")

    if spark_session is None:
        raise RuntimeError(
            "Spark session not found. Run this notebook in Databricks."
        )

    print(f"Spark version: {spark_session.version}")
    print("Spark session: available")

    return spark_session


spark_session = check_spark()

# COMMAND ----------

# Verify access to the annual report
def check_pdf(path):
    """Check whether the annual report exists at the configured path."""

    pdf_file = Path(path)

    if not pdf_file.is_file():
        raise FileNotFoundError(
            f"Annual report not found: {path}\n"
            "Check the Unity Catalog volume and file name."
        )

    file_size_mb = pdf_file.stat().st_size / (1024 * 1024)

    print(f"PDF found: {pdf_file.name}")
    print(f"PDF size: {file_size_mb:.2f} MB")

    return True


check_pdf(PDF_PATH)

# COMMAND ----------

# Inspect selected package availability
def inspect_packages(package_names):
    """Return installed versions of selected Python packages."""

    results = {}

    for package in package_names:
        try:
            version = metadata.version(package)
            results[package] = version
        except metadata.PackageNotFoundError:
            results[package] = "Not installed"

    return results


PACKAGES_TO_CHECK = [
    "pypdf",
    "pymupdf",
    "pandas",
    "numpy",
    "openai",
    "transformers",
    "sentence-transformers",
    "Pillow",
    "pytesseract",
]

package_versions = inspect_packages(PACKAGES_TO_CHECK)

for package, version in package_versions.items():
    print(f"{package}: {version}")

# COMMAND ----------

# Display project configuration
print("Project configuration:")

for key, value in PROJECT_CONFIG.items():
    print(f"{key}: {value}")

# COMMAND ----------

# Confirm environment checks
print("\nEnvironment checks completed successfully.")

