# ETL Sales Pipeline with Power BI

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0-orange.svg)](https://www.mysql.com/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Ready-yellow.svg)](https://powerbi.microsoft.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **End-to-end ETL pipeline:** Extract, Transform, Load sales data from CSV to MySQL, generate reports, and send automated emails.

---

## 🚀 Overview

This project automates the entire data pipeline for sales data:

- **Extract** from CSV files
- **Transform** (clean, calculate metrics, flag outliers)
- **Load** to MySQL database
- **Export** CSV for Power BI dashboards
- **Send** automated email reports

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **ETL Pipeline** | Extract CSV → Transform → Load to MySQL |
| 📈 **Dashboard Ready** | Export clean CSV for Power BI |
| 📧 **Email Reports** | Send summary + attachments automatically |
| 🔗 **API Integration** | Optional weather/exchange rate enrichment |
| 📁 **Modular Code** | Clean, maintainable, and extendable |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.8+** | Core language |
| **Pandas** | Data processing |
| **MySQL** | Database storage |
| **SQLAlchemy** | Database connection |
| **Power BI** | Dashboard visualization |
| **SMTP** | Email automation |

---

## 📥 Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/etl-sales-pipeline.git
cd etl-sales-pipeline

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.template .env
# Edit .env with your credentials