# AI SQL Analytics Copilot

An AI-powered data analytics application that converts natural-language business questions into SQL queries, executes them against a relational database, automatically corrects SQL errors, and generates business insights and visualizations.

Built using **Generative AI, Agentic AI, Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), LangGraph, and Machine Learning.**

## Project Overview

Traditional data analysis often requires users to understand SQL, database structures, and data visualization tools.

The AI SQL Analytics Copilot simplifies this process by allowing users to interact with databases using natural language.

Users can ask business questions, and the AI agent retrieves relevant database schemas, generates SQL queries, executes them, and presents the results with analytical insights.

## Key Features

- **Natural Language to SQL:** Converts business questions into SQL queries using an LLM.
- **RAG-Based Schema Retrieval:** Retrieves relevant database tables and columns using semantic search.
- **Agentic AI Workflow:** Uses LangGraph to coordinate schema retrieval, SQL generation, execution, and correction.
- **Self-Correcting SQL:** Attempts to correct failed SQL queries automatically, with a bounded retry workflow.
- **SQL Security:** Uses SQLGlot validation, read-only SQLite connections, SELECT-only query restrictions, and multiple-statement blocking.
- **Business Intelligence:** Uses Pandas to calculate business insights and summary statistics.
- **Interactive Visualizations:** Uses Plotly to display analytical charts.
- **Sales Forecasting:** Uses a Random Forest regression model to forecast sales from historical data.
- **Interactive Dashboard:** Provides an easy-to-use Streamlit interface.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| LLM | Groq, GPT-OSS-120B |
| AI Framework | LangChain |
| Agentic AI | LangGraph |
| RAG | Sentence Transformers, FAISS |
| Database | SQLite |
| SQL Validation | SQLGlot |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn, Random Forest |
| Visualization | Plotly |
| Frontend | Streamlit |
| Environment | Python-dotenv |

## System Architecture

```text
             User
               |
               v
       Streamlit Dashboard
               |
               v
       Natural Language Query
               |
               v
        LangGraph AI Agent
               |
               v
       RAG Schema Retrieval
               |
         FAISS Vector Store
               |
               v
        Groq LLM Integration
               |
               v
         SQL Generation
               |
               v
        SQL Validation
               |
               v
        SQLite Database
               |
          SQL Execution
               |
        +------+------+
        |             |
      Success       Failure
        |             |
        |        SQL Correction
        |             |
        |         Re-execution
        |             |
        +------+------+
               |
               v
       Pandas Business Insights
               |
               v
       Plotly Visualizations
               |
               v
        Results Dashboard
```

## Dataset

This project uses the **Brazilian E-Commerce Public Dataset by Olist**, sourced from Kaggle.

The dataset contains nine CSV files covering:

- Customers
- Geolocation
- Orders
- Order items
- Order payments
- Order reviews
- Products
- Sellers
- Product category translations

The CSV files are imported into an SQLite database for querying and analysis.

## Example Business Questions

Users can ask questions such as:

```text
How many customers are there?

What is the total revenue?

Show the top 10 best-selling products.

Show all orders with delivered status.

Show the top 5 product categories by total sales.

Show monthly sales.
```

The AI agent generates SQL queries and presents the corresponding results.

## Self-Correction Workflow

The application includes a bounded SQL correction workflow:

1. Generate an SQL query from the user's question.
2. Validate the generated SQL.
3. Execute the query against SQLite.
4. Capture execution errors.
5. Ask the LLM to generate a corrected query.
6. Retry execution within the configured attempt limit.

This reduces failures caused by incorrect table names, column names, or SQL syntax.

## SQL Security

The application implements several SQL safety measures:

- Only SELECT queries are permitted.
- INSERT, UPDATE, DELETE, and DROP operations are rejected.
- Multiple SQL statements are blocked.
- SQL queries are parsed and validated using SQLGlot.
- SQLite is opened in read-only mode.
- Query results are limited to a maximum of 100 rows.

**Note:** These are implemented safeguards, not a guarantee of complete protection against every possible SQL attack. Further security testing is required before production deployment.

## Sales Forecasting

A Random Forest regression model is used to forecast sales based on historical daily sales data.

Features include:

- Day, month, and year
- Day of the week
- Previous-day sales
- Previous-week sales
- Lag-based features
- Rolling average features

The model is evaluated using MAE, RMSE, and R², with a previous-week baseline for comparison.

The current historical dataset ends in 2018. Forecast dates are therefore historical evaluation examples, not current real-world predictions.

## Project Structure

```text
AI-SQL-Analytics-Copilot/
│
├── data/
│   ├── raw/
│   ├── olist.db
│   └── database_schema.txt
│
├── models/
│   ├── schema_faiss/
│   └── sales_forecasting_model.pkl
│
├── src/
│   ├── agent/
│   │   └── sql_agent.py
│   │
│   ├── rag/
│   │   ├── schema_rag.py
│   │   └── test_schema_rag.py
│   │
│   ├── analytics/
│   │   └── business_insights.py
│   │
│   ├── ml/
│   │   └── sales_forecasting.py
│   │
│   ├── sql_generator.py
│   ├── sql_executor.py
│   ├── create_database.py
│   ├── verify_database.py
│   ├── test_sql_agent.py
│   ├── test_sql_correction.py
│   └── test_sql_security.py
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env (not uploaded)
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-SQL-Analytics-Copilot.git

cd AI-SQL-Analytics-Copilot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload your API key to GitHub.

### 5. Prepare the database

Place the nine Olist CSV files inside `data/raw/`.

Run:

```bash
python src/create_database.py
```

### 6. Launch the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## Testing

The following component-level tests have been executed successfully:

| Test | Result |
|---|---|
| Groq LLM integration | Passed |
| Database verification | Passed |
| RAG schema retrieval | Passed |
| SQL generation | Passed |
| SQL execution | Passed |
| LangGraph agent workflow | Passed |
| SQL self-correction | Passed |
| SQL security test cases | Passed |
| Business insights | Passed |
| Sales forecasting | Tested |

## Future Improvements

- Improve SQL generation accuracy for complex business questions.
- Add conversational memory for follow-up queries.
- Improve SQL security and query execution controls.
- Add support for PostgreSQL and MySQL.
- Improve sales forecasting through additional models and validation.
- Add automated evaluation of generated SQL.
- Deploy the application to a cloud platform.

## Author

**Yuvasree M**

AI / Machine Learning Developer | Data Science Enthusiast

- GitHub: https://github.com/yuva274
- LinkedIn: https://linkedin.com/in/yuvasreem27

## Acknowledgements

- Olist Brazilian E-Commerce Dataset
- Groq
- LangChain and LangGraph
- Streamlit
- Hugging Face
## Project Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### SQL Query Results
![SQL Results](screenshots/sql-results.png)

### Business Insights
![Business Insights](screenshots/business-insights.png)
## System Architecture

```mermaid
flowchart TD
    A[User - Natural Language Query] --> B[Streamlit UI]
    B --> C[LangGraph AI Agent]
    C --> D[RAG - FAISS Schema Retrieval]
    D --> E[LLM - Groq]
    E --> F[SQL Generation]
    F --> G[SQL Validation - SQLGlot]
    G --> H[SQLite Database]
    H --> I[Pandas Business Analytics]
    I --> J[Plotly Visualizations]
    C --> K[Automatic SQL Correction]
    K --> F
    I --> L[Random Forest Sales Forecasting]
    J --> M[Streamlit Dashboard]
    L --> M

```
## Key AI Capabilities

- **LLM Integration:** Natural-language-to-SQL generation using Groq.
- **Agentic AI:** LangGraph workflow for multi-step query processing.
- **RAG:** FAISS-based database schema retrieval.
- **Self-Correction:** Automatic SQL error detection and correction.
- **SQL Security:** Read-only query validation using SQLGlot.
- **Business Intelligence:** Automated insights and interactive Plotly charts.
- **Machine Learning:** Random Forest-based sales forecasting.


## Testing and Validation

- Verified LLM-based SQL generation.
- Tested RAG-based schema retrieval.
- Validated SQL execution and automatic error correction.
- Tested blocking of DELETE, UPDATE, INSERT, DROP TABLE, and multiple SQL statements.
- Verified business insights and visualization workflows.
- Compared Random Forest forecasting performance against a baseline model.

---

**If you find this project interesting, consider giving the repository a star!**