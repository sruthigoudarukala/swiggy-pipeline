# Swiggy Data Pipeline 🍽️

An automated data quality pipeline for Swiggy customer data, combining Python data validation with n8n workflow automation and AI-powered failure analysis.

## 🔧 Tech Stack
- **Python** — data profiling & validation
- **ydata-profiling** — automated data profiling reports
- **Great Expectations (GX)** — data quality validation rules
- **Flask** — local API server
- **n8n** — workflow automation
- **Groq (Llama 3.3 70B)** — AI-generated failure analysis
- **Google Sheets** — data source
- **Gmail** — notifications

## 📂 Project Structure
| File | Description |
|------|-------------|
| `01_profiling.py` | Generates a profiling report (`swiggy_profile_report.html`) using ydata-profiling |
| `02_validation.py` | Runs 9 Great Expectations checks and saves `validation_result.json` |
| `server.py` | Flask API exposing pipeline results |
| `swiggy_customer_data.csv` | Sample dataset |
| `swiggy_workflow.json` | n8n workflow export |
| `validation_result.json` | Latest validation output |
| `gx/` | Great Expectations config & Data Docs |

## ✅ Validation Rules (9 checks)
1. `customer_id` is unique
2. `customer_id` is not null
3. `age` between 18–60
4. `avg_order_value` between 100–1500
5. `orders_last_30_days` between 0–20
6. `days_since_last_order` between 0–90
7. `churn` is 0 or 1
8. `coupon_used_last_month` is 0 or 1
9. `city` is one of: Bangalore, Hyderabad, Chennai, Mumbai

## 🔄 Workflow
