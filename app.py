import sys
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent
SRC_DIR = PROJECT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from agent.sql_agent import sql_agent
from analytics.business_insights import generate_business_insights
from ml.sales_forecasting import (
    train_sales_model,
    forecast_next_7_days
)

# ==========================================
# STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI SQL Analytics Copilot",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# PROFESSIONAL DARK DASHBOARD DESIGN
# ==========================================

st.markdown("""
<style>

/* GLOBAL BACKGROUND */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background-color: #0E1117 !important;
    color: #F5F7FA !important;
}

.block-container {
    padding: 1.5rem 2rem 1rem 2rem !important;
    max-width: 100% !important;
}

[data-testid="stHeader"] {
    background-color: #0E1117 !important;
}

/* HEADINGS */

h1, h2 {
    color: #FFFFFF !important;
    font-weight: 900 !important;
}

h1 {
    font-size: 40px !important;
}

h2 {
    font-size: 32px !important;
}

h3 {
    color: #C4B5FD !important;
    font-size: 25px !important;
    font-weight: 800 !important;
}

/* GENERAL TEXT */

p, li, label {
    color: #E5E7EB !important;
    font-size: 16px !important;
}

/* SIDEBAR */

[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {
    background-color: #151B2B !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F5F7FA !important;
}

/* SIDEBAR NAVIGATION */

[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: transparent !important;
    color: #FFFFFF !important;
    border-radius: 8px !important;
    padding: 8px !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #FFFFFF !important;
}

/* DATABASE CONNECTION MESSAGE */

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #142B24 !important;
    border: 1px solid #23845B !important;
    border-radius: 10px !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] span {
    color: #A7F3D0 !important;
}

/* BUSINESS QUESTION INPUT */

[data-testid="stTextArea"] {
    background-color: #1C2436 !important;
}

[data-testid="stTextArea"] textarea {
    background-color: #1C2436 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #8B5CF6 !important;
    border-radius: 10px !important;
}

[data-testid="stTextArea"] textarea::placeholder {
    color: #9CA3AF !important;
    -webkit-text-fill-color: #9CA3AF !important;
}

[data-testid="stTextArea"] textarea:focus {
    border: 1px solid #A78BFA !important;
    box-shadow: 0 0 5px #7C3AED !important;
}

/* SELECT BOXES */

[data-testid="stSelectbox"] > div > div {
    background-color: #1C2436 !important;
    color: #FFFFFF !important;
    border: 1px solid #6366F1 !important;
    border-radius: 8px !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #151B2B !important;
    color: #FFFFFF !important;
}

[role="option"] {
    background-color: #151B2B !important;
    color: #FFFFFF !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        90deg,
        #6366F1,
        #8B5CF6
    ) !important;

    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 24px !important;
    min-height: 45px !important;
    font-size: 16px !important;
    font-weight: 800 !important;
}

.stButton > button:hover {
    background: #6D28D9 !important;
    color: #FFFFFF !important;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background-color: #1C2436 !important;
    padding: 18px !important;
    border-radius: 12px !important;
    border: 1px solid #6366F1 !important;
}

[data-testid="stMetricLabel"] {
    color: #E5E7EB !important;
}

[data-testid="stMetricValue"] {
    color: #C4B5FD !important;
}

/* DATA TABLE */

[data-testid="stDataFrame"] {
    background-color: #151B2B !important;
    border: 1px solid #303B52 !important;
    border-radius: 10px !important;
}

/* SQL CODE BLOCK */

[data-testid="stCode"],
[data-testid="stCode"] > div,
.stCodeBlock {
    background-color: #151B2B !important;
    color: #A7F3D0 !important;
    border: 1px solid #6366F1 !important;
    border-radius: 10px !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    background-color: #1C2436 !important;
    border-radius: 10px !important;
    border: 1px solid #303B52 !important;
}

/* CAPTIONS */

[data-testid="stCaptionContainer"] p {
    color: #A5B4FC !important;
    font-size: 14px !important;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background-color: #151B2B !important;
    border: 1px solid #303B52 !important;
    border-radius: 10px !important;
}

/* DIVIDERS */

hr {
    border-color: #303B52 !important;
}

/* FOOTER */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("🤖 AI SQL Analytics Copilot")

st.markdown("""
**Intelligent Business Analytics Platform**

Ask questions about your e-commerce data using natural language.
Generate SQL, explore business insights, visualize results,
and perform machine learning-based sales forecasting.
""")

st.divider()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🤖 AI Copilot")
st.sidebar.caption("Intelligent Data Analytics")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "AI SQL Assistant",
        "Sales Forecasting",
        "About Project"
    ]
)

st.sidebar.divider()

st.sidebar.success("Database Connected")

st.sidebar.markdown("""
**Technology Stack**

- Groq LLM
- LangChain
- LangGraph
- FAISS RAG
- SQLite
- Pandas
- Random Forest
- Plotly
""")

st.sidebar.divider()

st.sidebar.caption("AI SQL Analytics Copilot | 2026")


# ==========================================
# AI SQL ASSISTANT
# ==========================================

if page == "AI SQL Assistant":

    st.header("💬 AI SQL Assistant")

    st.write(
        "Ask a business question. The AI agent retrieves "
        "relevant database schema, generates SQL, executes "
        "the query and presents visual insights."
    )

    question = st.text_area(
        "Enter your business question",
        placeholder=(
            "Example: Show the top 5 product categories "
            "by total sales."
        ),
        height=110
    )

    if st.button("🚀 Generate Insights", type="primary"):

        if not question.strip():

            st.warning("Please enter a business question.")

        else:

            st.session_state.pop("sql_result", None)

            with st.spinner(
                "AI agent is analyzing your question..."
            ):

                try:

                    initial_state = {
                        "question": question,
                        "schema": "",
                        "sql_query": "",
                        "query_results": "",
                        "error": "",
                        "attempts": 0
                    }

                    result = sql_agent.invoke(initial_state)

                    if result.get("error"):

                        st.error(
                            f"SQL execution failed: {result['error']}"
                        )

                    else:

                        st.session_state["sql_result"] = result

                except Exception as error:

                    st.error(f"An error occurred: {error}")

    # ==========================================
    # DISPLAY QUERY RESULTS
    # ==========================================

    if "sql_result" in st.session_state:

        result = st.session_state["sql_result"]

        st.divider()

        st.subheader("🧠 Generated SQL Query")

        st.code(
            result["sql_query"],
            language="sql"
        )

        st.caption(
            f"SQL Generation Attempts: {result['attempts']}"
        )

        try:

            from sql_executor import execute_sql

            columns, rows = execute_sql(
                result["sql_query"]
            )

            if rows:

                df = pd.DataFrame(
                    rows,
                    columns=columns
                )

                # QUERY RESULTS

                st.subheader("📋 Query Results")

                st.dataframe(
                    df,
                    use_container_width=True
                )

                # BUSINESS INSIGHTS

                st.subheader("📊 Business Insights")

                insights = generate_business_insights(
                    columns,
                    rows
                )

                numeric_insights = {
                    key: value
                    for key, value in insights.items()
                    if isinstance(value, (int, float))
                }

                if numeric_insights:

                    metric_columns = st.columns(
                        min(3, len(numeric_insights))
                    )

                    for index, (key, value) in enumerate(
                        numeric_insights.items()
                    ):

                        with metric_columns[
                            index % len(metric_columns)
                        ]:

                            st.metric(
                                key.replace("_", " ").title(),
                                (
                                    f"{value:,.2f}"
                                    if isinstance(value, float)
                                    else f"{value:,}"
                                )
                            )

                # INTERACTIVE VISUALIZATION

                st.divider()

                st.subheader(
                    "📈 Interactive Data Visualization"
                )

                numeric_columns = df.select_dtypes(
                    include="number"
                ).columns.tolist()

                categorical_columns = df.select_dtypes(
                    include=["object", "string"]
                ).columns.tolist()

                if numeric_columns and categorical_columns:

                    col1, col2 = st.columns(2)

                    with col1:

                        x_column = st.selectbox(
                            "Select Category",
                            categorical_columns
                        )

                    with col2:

                        y_column = st.selectbox(
                            "Select Numeric Value",
                            numeric_columns
                        )

                    chart_type = st.selectbox(
                        "Select Visualization Type",
                        [
                            "Bar Chart",
                            "Line Chart",
                            "Area Chart",
                            "Pie Chart"
                        ]
                    )

                    if chart_type == "Bar Chart":

                        fig = px.bar(
                            df,
                            x=x_column,
                            y=y_column,
                            title=f"{y_column} by {x_column}",
                            text_auto=".2s"
                        )

                    elif chart_type == "Line Chart":

                        fig = px.line(
                            df,
                            x=x_column,
                            y=y_column,
                            markers=True,
                            title=f"{y_column} by {x_column}"
                        )

                    elif chart_type == "Area Chart":

                        fig = px.area(
                            df,
                            x=x_column,
                            y=y_column,
                            title=f"{y_column} by {x_column}"
                        )

                    else:

                        fig = px.pie(
                            df,
                            names=x_column,
                            values=y_column,
                            title=f"{y_column} Distribution"
                        )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="#0E1117",
                        plot_bgcolor="#151B2B",
                        font=dict(
                            color="#F5F7FA",
                            size=16,
                            family="Arial"
                        ),
                        title_font=dict(
                            size=23,
                            color="#C4B5FD"
                        ),
                        legend_font=dict(size=15)
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                elif len(numeric_columns) >= 2:

                    st.subheader(
                        "Numeric Data Visualization"
                    )

                    fig = px.scatter(
                        df,
                        x=numeric_columns[0],
                        y=numeric_columns[1],
                        title="Relationship Between Numeric Values"
                    )

                    fig.update_layout(
                        template="plotly_dark",
                        paper_bgcolor="#0E1117",
                        plot_bgcolor="#151B2B",
                        font=dict(
                            size=16,
                            color="#F5F7FA"
                        )
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

                else:

                    st.info(
                        "This query does not contain suitable "
                        "columns for automatic graph generation."
                    )

            else:

                st.info("The query returned no records.")

        except Exception as error:

            st.error(
                f"Analytics or visualization error: {error}"
            )


# ==========================================
# SALES FORECASTING
# ==========================================

elif page == "Sales Forecasting":

    st.header("📈 Sales Forecasting")

    st.write("""
    Use a Random Forest machine learning model to analyze
    historical sales patterns and generate a seven-day
    demonstration forecast.
    """)

    if st.button(
        "🚀 Train Model & Forecast",
        type="primary"
    ):

        with st.spinner(
            "Training the Random Forest model..."
        ):

            try:

                model, historical_df, features = (
                    train_sales_model()
                )

                forecast_df = forecast_next_7_days(
                    model,
                    historical_df,
                    features
                )

                st.session_state["forecast_df"] = forecast_df
                st.session_state["historical_df"] = historical_df

            except Exception as error:

                st.error(f"Forecasting failed: {error}")

    if "forecast_df" in st.session_state:

        forecast_df = st.session_state["forecast_df"]
        historical_df = st.session_state["historical_df"]

        st.divider()

        st.subheader("🔮 Seven-Day Sales Forecast")

        st.dataframe(
            forecast_df,
            use_container_width=True
        )

        # FORECAST CHART

        st.subheader("Predicted Sales Trend")

        fig = px.line(
            forecast_df,
            x="date",
            y="predicted_sales",
            markers=True,
            title="Seven-Day Sales Forecast"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0E1117",
            plot_bgcolor="#151B2B",
            font=dict(
                size=16,
                color="#F5F7FA"
            ),
            title_font=dict(
                size=23,
                color="#C4B5FD"
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # HISTORICAL CHART

        st.subheader("Historical Sales Analysis")

        recent_history = historical_df.tail(30)

        history_fig = px.line(
            recent_history,
            x="sale_date",
            y="daily_sales",
            markers=True,
            title="Last 30 Reliable Historical Days"
        )

        history_fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0E1117",
            plot_bgcolor="#151B2B",
            font=dict(
                size=16,
                color="#F5F7FA"
            ),
            title_font=dict(
                size=23,
                color="#C4B5FD"
            )
        )

        st.plotly_chart(
            history_fig,
            use_container_width=True
        )

        # FORECAST METRICS

        total_forecast = forecast_df[
            "predicted_sales"
        ].sum()

        average_forecast = forecast_df[
            "predicted_sales"
        ].mean()

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Predicted Sales",
            f"R$ {total_forecast:,.2f}"
        )

        col2.metric(
            "Average Daily Predicted Sales",
            f"R$ {average_forecast:,.2f}"
        )

        st.info(
            "Note: This forecast uses historical Olist data "
            "ending in 2018. Forecast dates are retrospective "
            "demonstration predictions, not current sales forecasts."
        )


# ==========================================
# ABOUT PROJECT
# ==========================================

elif page == "About Project":

    st.header("🚀 About AI SQL Analytics Copilot")

    st.write("""
    AI SQL Analytics Copilot is an intelligent business
    analytics application that combines Generative AI,
    Retrieval Augmented Generation, Agentic AI, SQL analytics
    and Machine Learning.
    """)

    st.divider()

    st.subheader("🛠 Technology Stack")

    technologies = {
        "Large Language Model": "Groq - GPT-OSS-120B",
        "Agent Framework": "LangGraph",
        "LLM Framework": "LangChain",
        "Retrieval Augmented Generation": "Sentence Transformers + FAISS",
        "Database": "SQLite",
        "SQL Validation": "SQLGlot",
        "Data Processing": "Pandas and NumPy",
        "Machine Learning": "Random Forest Regressor",
        "Visualization": "Plotly",
        "Frontend": "Streamlit"
    }

    for technology, description in technologies.items():

        st.markdown(
            f"**{technology}:** {description}"
        )

    st.divider()

    st.subheader("✨ Core Features")

    st.markdown("""
    - Natural-language-to-SQL generation
    - Schema-aware retrieval using RAG
    - LangGraph-based agent workflow
    - Automatic SQL error correction
    - Read-only SQL execution
    - SQL security validation
    - Automated business insights
    - Interactive Plotly visualizations
    - Seven-day historical sales forecasting
    """)

    st.divider()

    st.subheader("📂 Dataset")

    st.write("""
    Dataset: Brazilian E-Commerce Public Dataset by Olist.

    The application uses nine CSV datasets stored in
    a SQLite database for business analytics.
    """)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AI SQL Analytics Copilot | Built with Python, "
    "Generative AI, Agentic AI and Machine Learning"
)
