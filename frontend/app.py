
# ============================================================
# ASKMYDATA - AI POWERED BUSINESS INTELLIGENCE APPLICATION
# ============================================================

import sys
from pathlib import Path
from datetime import datetime

import streamlit as st
import pandas as pd

# ------------------------------------------------------------
# PROJECT IMPORT PATH
# ------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ------------------------------------------------------------
# BACKEND IMPORTS
# ------------------------------------------------------------

from backend.sql_generator import generate_sql
from backend.sql_executor import execute_sql
from backend.data_analyzer import analyze_data
from backend.visualization import generate_visualization

from backend.insight_generator import generate_insights

from backend.chat_storage import (
    save_analysis,
    get_chat_history,
    get_analysis
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AskMyData | AI Business Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# PROFESSIONAL DASHBOARD CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F9FC;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1600px;
}

/* Main heading */

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 0;
}

.main-subtitle {
    font-size: 14px;
    color: #64748B;
    margin-top: 5px;
}

/* Section headings */

.section-heading {
    color: #172554;
    font-size: 21px;
    font-weight: 750;
    margin-top: 20px;
    margin-bottom: 12px;
}

/* KPI cards */

div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #E2E8F0;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(15,23,42,0.04);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #172554;
    font-weight: 750;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #F0F4FA;
    border-right: 1px solid #E2E8F0;
}

/* Buttons */

.stButton > button {
    border-radius: 9px;
    font-weight: 600;
    min-height: 38px;
}

/* Expanders */

div[data-testid="stExpander"] {
    background-color: white;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

/* Dataframe */

div[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "selected_id" not in st.session_state:
    st.session_state.selected_id = None

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if "current_result" not in st.session_state:
    st.session_state.current_result = None


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_number(value):

    if pd.isna(value):
        return "N/A"

    value = float(value)

    if abs(value) >= 1_000_000:
        return f"{value / 1_000_000:.2f}M"

    if abs(value) >= 1_000:
        return f"{value:,.2f}"

    return f"{value:,.2f}"


def format_date(value):

    if value is None:
        return "Date unavailable"

    if isinstance(value, str):
        return value

    return value.strftime("%d %b %Y, %I:%M %p")


# ============================================================
# ANALYSIS PIPELINE
# ============================================================

def create_analysis(question):

    # 1. Generate SQL
    sql = generate_sql(question)

    # 2. Execute PostgreSQL query
    df = execute_sql(sql)

    # 3. Analyze actual query results
    analysis = analyze_data(df)

    # 4. Generate business insights
    insights = generate_insights(
        question,
        sql,
        df,
        analysis
    )

    # 5. Generate ONE question-aware visualization
    chart = generate_visualization(
        df,
        question
    )

    # 6. Save permanently in PostgreSQL
    conversation_id = save_analysis(
        question,
        sql,
        df,
        analysis,
        insights
    )

    return {
        "id": conversation_id,
        "question": question,
        "sql": sql,
        "df": df,
        "analysis": analysis,
        "insights": insights,
        "chart": chart,
        "created_at": datetime.now()
    }


# ============================================================
# LOAD SAVED ANALYSIS
# ============================================================

def load_saved_analysis(conversation_id):

    saved = get_analysis(conversation_id)

    if saved is None:
        return None

    df = saved["query_results"]

    question = saved["user_question"]

    # Recreate the chart from saved results
    # No new SQL query is executed.
    chart = generate_visualization(
        df,
        question
    )

    return {
        "id": saved["conversation_id"],
        "question": question,
        "sql": saved["generated_sql"],
        "df": df,
        "analysis": saved["analysis"],
        "insights": saved["business_insights"],
        "chart": chart,
        "created_at": saved["created_at"]
    }


# ============================================================
# SIDEBAR - PERSISTENT CHAT HISTORY
# ============================================================

with st.sidebar:

    st.markdown("# 📊 AskMyData")

    st.caption("AI-Powered Business Intelligence")

    st.divider()

    if st.button(
        "＋ New Analysis",
        use_container_width=True,
        type="primary"
    ):

        st.session_state.selected_id = None
        st.session_state.current_result = None

        st.rerun()

    st.markdown("### 💬 Chat History")

    try:

        history = get_chat_history(limit=100)

        if not history:

            st.info(
                "Your previous analyses will appear here."
            )

        else:

            for item in history:

                label = item["user_question"]

                if len(label) > 35:
                    label = label[:35] + "..."

                selected = (
                    item["conversation_id"]
                    == st.session_state.selected_id
                )

                if st.button(
                    f"💬 {label}",
                    key=f"history_{item['conversation_id']}",
                    use_container_width=True,
                    type="primary" if selected else "secondary"
                ):

                    st.session_state.selected_id = (
                        item["conversation_id"]
                    )

                    st.session_state.current_result = None

                    st.rerun()

        st.divider()

        st.caption(
            f"Total saved analyses: {len(history)}"
        )

    except Exception as e:

        st.error("Unable to load chat history.")

        with st.expander("Technical details"):
            st.exception(e)

    st.caption("Powered by PostgreSQL + Groq AI")


# ============================================================
# MAIN DASHBOARD HEADER
# ============================================================

st.markdown(
    '<div class="main-title">Business Analytics Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">'
    'Ask questions. Discover patterns. Make better decisions.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# ============================================================
# QUESTION INPUT
# ============================================================

st.markdown(
    "### 🔍 Ask Your Business Question"
)

question = st.chat_input(
    "Example: Which product categories generate the highest revenue?"
)


# ============================================================
# PROCESS NEW QUESTION
# ============================================================

if question:

    try:

        with st.status(
            "AskMyData is analysing your question...",
            expanded=True
        ) as status:

            st.write("Understanding your business question...")

            st.write("Generating PostgreSQL query...")

            st.write("Executing database query...")

            st.write("Calculating business metrics...")

            st.write("Generating business insights...")

            st.write("Selecting the most relevant visualization...")

            result = create_analysis(question)

            status.update(
                label="Analysis completed successfully!",
                state="complete",
                expanded=False
            )

        st.session_state.selected_id = result["id"]

        st.session_state.current_result = result

        st.rerun()

    except Exception as e:

        st.error(
            "Unable to complete your analysis. "
            "Please check your question or database connection."
        )

        with st.expander("Technical error details"):
            st.exception(e)


# ============================================================
# PROCESS SUGGESTED QUESTIONS
# ============================================================

if st.session_state.pending_question:

    pending_question = st.session_state.pending_question

    st.session_state.pending_question = None

    try:

        with st.spinner("Analysing your business data..."):

            result = create_analysis(pending_question)

        st.session_state.selected_id = result["id"]

        st.session_state.current_result = result

        st.rerun()

    except Exception as e:

        st.error(f"Analysis failed: {e}")

        with st.expander("Technical error details"):
            st.exception(e)


# ============================================================
# GET SELECTED ANALYSIS
# ============================================================

selected = st.session_state.current_result

if selected is None and st.session_state.selected_id:

    try:

        selected = load_saved_analysis(
            st.session_state.selected_id
        )

        st.session_state.current_result = selected

    except Exception as e:

        st.error("Unable to retrieve the selected analysis.")

        with st.expander("Technical error details"):
            st.exception(e)


# ============================================================
# DISPLAY SELECTED ANALYSIS
# ============================================================

if selected:

    df = selected["df"]

    analysis = selected["analysis"]

    st.divider()

    # --------------------------------------------------------
    # QUESTION DETAILS
    # --------------------------------------------------------

    st.markdown("### 📌 Your Business Question")

    st.info(selected["question"])

    st.caption(
        f"Generated on {format_date(selected['created_at'])}"
    )

    # --------------------------------------------------------
    # EMPTY DATA CHECK
    # --------------------------------------------------------

    if df.empty:

        st.warning(
            "No matching records were found. "
            "Try asking your question differently."
        )

    else:

        # ----------------------------------------------------
        # KEY PERFORMANCE INDICATORS
        # ----------------------------------------------------

        st.markdown(
            '<div class="section-heading">'
            '📈 Key Performance Overview'
            '</div>',
            unsafe_allow_html=True
        )

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        metric_columns = st.columns(3)

        metric_columns[0].metric(
            "Records Found",
            f"{len(df):,}"
        )

        metric_columns[1].metric(
            "Columns Analysed",
            len(df.columns)
        )

        if numeric_columns:

            first_numeric = numeric_columns[0]

            metric_columns[2].metric(
                f"Average {first_numeric.replace('_', ' ').title()}",
                format_number(df[first_numeric].mean())
            )

        else:

            metric_columns[2].metric(
                "Data Type",
                "Categorical"
            )

        # ----------------------------------------------------
        # ONE QUESTION-MATCHED VISUALIZATION
        # ----------------------------------------------------

        st.markdown(
            '<div class="section-heading">'
            '📊 Business Visualization'
            '</div>',
            unsafe_allow_html=True
        )

        chart = selected["chart"]

        if chart is not None:

            st.plotly_chart(
                chart,
                use_container_width=True,
                key=f"chart_{selected['id']}"
            )

            st.caption(
                "This visualization is generated from the actual "
                "query results and selected according to your question."
            )

        else:

            st.info(
                "A suitable chart could not be generated from these "
                "result columns. Please inspect the data table."
            )

        # ----------------------------------------------------
        # BUSINESS INSIGHTS
        # ----------------------------------------------------

        st.markdown(
            '<div class="section-heading">'
            '💡 AI Business Insights'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <div style="
                background:white;
                padding:20px;
                border-radius:12px;
                border:1px solid #E2E8F0;
            ">
            """,
            unsafe_allow_html=True
        )

        st.markdown(selected["insights"])

        st.markdown("</div>", unsafe_allow_html=True)

        # ----------------------------------------------------
        # DETAILED QUERY RESULTS
        # ----------------------------------------------------

        with st.expander(
            "📋 View Detailed Query Results",
            expanded=False
        ):

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            csv_data = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇ Download CSV",
                data=csv_data,
                file_name="askmydata_results.csv",
                mime="text/csv",
                key=f"download_{selected['id']}"
            )

        # ----------------------------------------------------
        # OPTIONAL SQL QUERY
        # ----------------------------------------------------

        with st.expander(
            "⚙️ View Generated SQL Query",
            expanded=False
        ):

            st.caption(
                "PostgreSQL query generated by the AI."
            )

            st.code(
                selected["sql"],
                language="sql"
            )

            st.download_button(
                "⬇ Download SQL",
                data=selected["sql"],
                file_name="generated_query.sql",
                mime="text/sql",
                key=f"sql_download_{selected['id']}"
            )


# ============================================================
# WELCOME SCREEN
# ============================================================

else:

    st.markdown(
        "## Welcome to AskMyData 👋"
    )

    st.write(
        "Your AI business analyst is ready. "
        "Ask a question about your e-commerce data "
        "and receive a complete analysis."
    )

    st.markdown(
        "### Try asking these questions"
    )

    examples = [

        "Show the top 10 product categories by revenue",

        "Which Brazilian states have the highest number of customers?",

        "What is the monthly sales trend?",

        "Identify the top 10 sellers by revenue",

        "What is the average customer review score?",

        "Analyse customer repeat purchase behaviour",

        "What is the distribution of payment methods?",

        "What is the average delivery time?"
    ]

    for i, example in enumerate(examples):

        if st.button(
            f"🔎 {example}",
            key=f"example_{i}",
            use_container_width=True
        ):

            st.session_state.pending_question = example

            st.rerun()
