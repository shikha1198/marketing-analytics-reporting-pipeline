import os

from config import REPORT_MONTH
from src.database import get_connection
from src.export_excel import export_results

connection = get_connection()
cursor = connection.cursor()

results = {}

# ===========================================
# KPI QUERIES
# ===========================================

kpi_folder = "sql/kpi"

for sql_file in os.listdir(kpi_folder):

    print(f"Running: {sql_file}")

    with open(f"{kpi_folder}/{sql_file}", "r") as file:
        query = file.read()

    question_marks = query.count("?")

    if question_marks == 0:
        cursor.execute(query)

    elif question_marks == 1:
        cursor.execute(query, (REPORT_MONTH,))

    elif question_marks == 2:
        cursor.execute(query, (REPORT_MONTH, REPORT_MONTH))

    result = cursor.fetchone()

    results[sql_file.replace(".sql", "")] = result[0]


# ===========================================
# TREND QUERIES
# ===========================================

trend_folder = "sql/trends"

for sql_file in os.listdir(trend_folder):

    print(f"Running: {sql_file}")

    with open(f"{trend_folder}/{sql_file}", "r") as file:
        query = file.read()

    cursor.execute(query)

    result = cursor.fetchall()

    results[sql_file.replace(".sql", "")] = result


# ===========================================
# PRINT RESULTS
# ===========================================

print(results)

# ===========================================
# EXPORT TO EXCEL
# ===========================================

export_results(results)

connection.close()