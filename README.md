# 📊 Marketing Analytics Reporting Pipeline

## 🚀 Overview

This project simulates an end-to-end Marketing Analytics Reporting Pipeline similar to the reporting systems used by e-commerce and product companies.

The pipeline automatically:

- Generates realistic customer, order and session data
- Stores data in SQLite
- Executes SQL queries dynamically
- Calculates business KPIs
- Generates Excel reports with multiple sheets

---

# 🛠️ Tech Stack

- Python
- SQL
- SQLite
- OpenPyXL
- Faker
- Git

---

# 🏗️ Architecture

```
                    Marketing Analytics Pipeline

                    +----------------------+
                    | Fake Data Generator  |
                    +----------+-----------+
                               |
                               v
                    +----------------------+
                    |   SQLite Database    |
                    +----------+-----------+
                               |
                               v
                    +----------------------+
                    | Dynamic SQL Runner   |
                    +----------+-----------+
                               |
                  +------------+-------------+
                  |                          |
                  v                          v
             KPI Queries               Trend Queries
                  |                          |
                  +------------+-------------+
                               |
                               v
                    +----------------------+
                    | Excel Report (.xlsx) |
                    +----------------------+
```

---

# 📁 Project Structure

```
marketing_pipeline/

├── data/
├── output/
├── sql/
│   ├── kpi/
│   └── trends/
├── src/
│   ├── database.py
│   ├── export_excel.py
│   ├── generate_customers.py
│   ├── generate_orders.py
│   ├── generate_sessions.py
├── config.py
├── create_database.py
├── run_pipeline.py
├── requirements.txt
└── README.md
```

---

# 📈 KPIs Generated

- Customer Count
- Total Orders
- Total Sessions
- GMV
- Average Order Value (AOV)
- Active Cities
- Monthly Active Users (MAU)
- New Users
- Returning Users
- Conversion Rate
- Repeat Purchase Rate
- Revenue Per Customer

---

# 📊 Trend Reports

- Monthly Revenue Trend
- Top 10 Cities by GMV

---

# ▶️ How to Run

### Clone the repository

```bash
git clone <repository-url>
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Generate Database

```bash
python create_database.py
```

### Run Reporting Pipeline

```bash
python run_pipeline.py
```

The Excel report will be created in:

```
output/monthly_report.xlsx
```

---

# 🔮 Future Improvements

- Snowflake Integration
- Airflow Scheduling
- Email Automation
- Power BI Dashboard