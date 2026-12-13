
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


# =====================================================
# ASKMYDATA - INTELLIGENT DATA VISUALIZATION ENGINE
# =====================================================

COLOR_SEQUENCE = [
    "#6366F1",
    "#06B6D4",
    "#10B981",
    "#F59E0B",
    "#EF4444",
    "#8B5CF6",
    "#EC4899",
    "#14B8A6",
    "#F97316",
    "#3B82F6"
]

COLOR_SCALE = "Tealgrn"
CHART_TEMPLATE = "plotly_white"


# =====================================================
# 1. DETECT COLUMN TYPES
# =====================================================

def find_numeric_columns(df):
    """Identify numeric columns suitable for visualization."""

    return [
        col
        for col in df.select_dtypes(include="number").columns
        if df[col].nunique(dropna=True) > 1
    ]


def find_categorical_columns(df):
    """Identify categorical columns."""

    columns = []

    for col in df.columns:

        if (
            pd.api.types.is_object_dtype(df[col])
            or isinstance(df[col].dtype, pd.CategoricalDtype)
            or pd.api.types.is_string_dtype(df[col])
        ):

            if df[col].nunique(dropna=True) > 0:
                columns.append(col)

    return columns


def find_date_columns(df):
    """Identify date and datetime columns."""

    date_columns = []

    date_keywords = [
        "date", "time", "month", "year", "day"
    ]

    for col in df.columns:

        if pd.api.types.is_datetime64_any_dtype(df[col]):
            date_columns.append(col)
            continue

        if any(word in col.lower() for word in date_keywords):

            parsed = pd.to_datetime(
                df[col],
                errors="coerce"
            )

            if parsed.notna().mean() >= 0.7:
                date_columns.append(col)

    return list(dict.fromkeys(date_columns))


# =====================================================
# 2. IDENTIFY THE MOST RELEVANT NUMERIC MEASURE
# =====================================================

def choose_measure(numeric_columns, question):

    if not numeric_columns:
        return None

    question = question.lower()

    keyword_groups = {
        "revenue": [
            "revenue", "sales", "amount",
            "payment", "price", "total"
        ],
        "profit": [
            "profit", "margin", "income"
        ],
        "orders": [
            "order", "orders", "count", "volume"
        ],
        "customers": [
            "customer", "customers", "buyer"
        ],
        "quantity": [
            "quantity", "units", "items"
        ],
        "rating": [
            "review", "rating", "score"
        ],
        "delivery": [
            "delivery", "duration", "days"
        ]
    }

    for words in keyword_groups.values():

        if any(word in question for word in words):

            for col in numeric_columns:

                if any(word in col.lower() for word in words):
                    return col

    # Avoid selecting ID and sequence columns unnecessarily.
    excluded = [
        "id", "index", "zip", "postal"
    ]

    for col in numeric_columns:

        if not any(word in col.lower() for word in excluded):
            return col

    return numeric_columns[0]


# =====================================================
# 3. IDENTIFY THE MOST RELEVANT CATEGORY
# =====================================================

def choose_category(categorical_columns, question, df):

    if not categorical_columns:
        return None

    question = question.lower()

    preferred_groups = {
        "category": ["category"],
        "product": ["product"],
        "seller": ["seller"],
        "customer": ["customer", "buyer"],
        "state": ["state", "region"],
        "payment": ["payment", "method"],
        "status": ["status"],
        "city": ["city"],
        "review": ["review"]
    }

    # Give priority to categories mentioned in the question.
    for words in preferred_groups.values():

        if any(word in question for word in words):

            for col in categorical_columns:

                if any(word in col.lower() for word in words):
                    return col

    # Otherwise prefer a category with a manageable number
    # of distinct values.
    candidates = [
        col for col in categorical_columns
        if 1 < df[col].nunique(dropna=True) <= 50
    ]

    return candidates[0] if candidates else categorical_columns[0]


# =====================================================
# 4. PROFESSIONAL CHART DESIGN
# =====================================================

def style_chart(fig, height=460):

    fig.update_layout(
        template=CHART_TEMPLATE,
        height=height,

        font=dict(
            family="Arial",
            size=13,
            color="#1E293B"
        ),

        title=dict(
            x=0.02,
            xanchor="left",
            font=dict(
                size=19,
                color="#172554"
            )
        ),

        paper_bgcolor="white",
        plot_bgcolor="white",

        margin=dict(
            l=45,
            r=35,
            t=80,
            b=55
        ),

        hoverlabel=dict(
            bgcolor="#172554",
            font_size=13,
            font_color="white"
        ),

        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(
        showgrid=False,
        automargin=True
    )

    fig.update_yaxes(
        gridcolor="#E2E8F0",
        zeroline=False,
        automargin=True
    )

    return fig


def create_chart(title, fig, description):

    return {
        "title": title,
        "figure": style_chart(fig),
        "description": description
    }


# =====================================================
# 5. TREND ANALYSIS
# =====================================================

def create_trend_chart(df, date_column, measure):

    trend_df = df.copy()

    trend_df[date_column] = pd.to_datetime(
        trend_df[date_column],
        errors="coerce"
    )

    trend_df = trend_df.dropna(
        subset=[date_column, measure]
    ).sort_values(date_column)

    if trend_df.empty:
        return None

    fig = px.line(
        trend_df,
        x=date_column,
        y=measure,
        markers=True,

        color_discrete_sequence=[
            "#6366F1"
        ],

        title=f"{measure.replace('_', ' ').title()} Over Time",

        labels={
            date_column: "Date",
            measure: measure.replace("_", " ").title()
        }
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8)
    )

    return create_chart(
        "Trend Analysis",
        fig,
        "Shows how the selected business metric changes over time."
    )


# =====================================================
# 6. CATEGORY COMPARISON
# =====================================================

def create_bar_chart(df, category, measure, question):

    grouped_df = (
        df.groupby(category, dropna=False)[measure]
        .sum()
        .reset_index()
        .sort_values(measure, ascending=False)
    )

    ranking_keywords = [
        "top", "highest", "best",
        "most", "lowest", "bottom", "ranking"
    ]

    if any(word in question.lower() for word in ranking_keywords):
        grouped_df = grouped_df.head(15)

    fig = px.bar(
        grouped_df,
        x=measure,
        y=category,

        orientation="h",

        color=measure,

        color_continuous_scale="Tealgrn",

        text=measure,

        title=(
            f"{measure.replace('_', ' ').title()} "
            f"by {category.replace('_', ' ').title()}"
        ),

        labels={
            measure: measure.replace("_", " ").title(),
            category: category.replace("_", " ").title()
        }
    )

    fig.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        },
        coloraxis_showscale=False
    )

    fig.update_traces(
        texttemplate="%{text:,.3s}",
        textposition="outside",
        hovertemplate=(
            "%{y}<br>"
            "Value: %{x:,.2f}"
            "<extra></extra>"
        )
    )

    return create_chart(
        "Category Comparison",
        fig,
        "Compares business performance across different categories."
    )


# =====================================================
# 7. DISTRIBUTION ANALYSIS
# =====================================================

def create_donut_chart(df, category, measure):

    grouped_df = (
        df.groupby(category, dropna=False)[measure]
        .sum()
        .reset_index()
        .sort_values(measure, ascending=False)
    )

    grouped_df = grouped_df.head(12)

    fig = px.pie(
        grouped_df,
        names=category,
        values=measure,

        hole=0.55,

        color_discrete_sequence=COLOR_SEQUENCE,

        title=f"{measure.replace('_', ' ').title()} Distribution"
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",

        hovertemplate=(
            "%{label}<br>"
            "Value: %{value:,.2f}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        )
    )

    fig.update_layout(
        uniformtext_minsize=10,
        uniformtext_mode="hide"
    )

    return create_chart(
        "Distribution Analysis",
        fig,
        "Displays the contribution of each category to the total."
    )


# =====================================================
# 8. HISTOGRAM AND BOX PLOT
# =====================================================

def create_distribution_chart(df, measure):

    fig = px.histogram(
        df,
        x=measure,

        nbins=30,

        marginal="box",

        color_discrete_sequence=[
            "#8B5CF6"
        ],

        title=f"Distribution of {measure.replace('_', ' ').title()}"
    )

    fig.update_traces(
        marker_line_color="white",
        marker_line_width=1
    )

    return create_chart(
        "Statistical Distribution",
        fig,
        "Shows the frequency, spread and distribution of numeric values."
    )


# =====================================================
# 9. SCATTER PLOT
# =====================================================

def create_scatter_chart(df, x_column, y_column):

    fig = px.scatter(
        df,

        x=x_column,
        y=y_column,

        color_discrete_sequence=[
            "#EC4899"
        ],

        title=(
            f"{y_column.replace('_', ' ').title()} "
            f"vs {x_column.replace('_', ' ').title()}"
        ),

        labels={
            x_column: x_column.replace("_", " ").title(),
            y_column: y_column.replace("_", " ").title()
        }
    )

    if len(df) >= 3:

        fig.update_traces(
            marker=dict(
                size=10,
                opacity=0.75
            )
        )

    return create_chart(
        "Relationship Analysis",
        fig,
        "Explores the relationship between two numeric measures."
    )


# =====================================================
# 10. CORRELATION HEATMAP
# =====================================================

def create_correlation_heatmap(df, numeric_columns):

    correlation = df[numeric_columns].corr()

    fig = px.imshow(
        correlation,

        text_auto=".2f",

        color_continuous_scale="RdBu_r",

        zmin=-1,
        zmax=1,

        aspect="auto",

        title="Correlation Heatmap"
    )

    fig.update_layout(
        coloraxis_colorbar=dict(
            title="Correlation"
        )
    )

    return create_chart(
        "Correlation Heatmap",
        fig,
        "Shows the strength and direction of relationships between numeric columns."
    )


# =====================================================
# 11. INTELLIGENT VISUALIZATION SELECTION
# =====================================================

def generate_visualizations(question, df):
    """
    Select and generate visualizations using:
    - User's natural-language question
    - Actual DataFrame columns
    - Numeric, categorical and date information

    Returns a list of chart dictionaries.
    """

    if df is None or df.empty:
        return []

    df = df.copy()
    question = (question or "").lower()

    numeric_columns = find_numeric_columns(df)

    categorical_columns = find_categorical_columns(df)

    date_columns = find_date_columns(df)

    measure = choose_measure(
        numeric_columns,
        question
    )

    category = choose_category(
        categorical_columns,
        question,
        df
    )

    charts = []

    # --------------------------------------
    # QUESTION INTENT DETECTION
    # --------------------------------------

    trend_requested = any(
        word in question
        for word in [
            "trend", "monthly", "yearly",
            "daily", "over time", "growth",
            "timeline", "sales performance"
        ]
    )

    distribution_requested = any(
        word in question
        for word in [
            "distribution", "share", "percentage",
            "proportion", "breakdown", "split",
            "composition"
        ]
    )

    correlation_requested = any(
        word in question
        for word in [
            "correlation", "relationship",
            "associated", "against"
        ]
    )

    statistical_requested = any(
        word in question
        for word in [
            "spread", "frequency", "histogram",
            "variation", "outlier", "distribution"
        ]
    )

    ranking_requested = any(
        word in question
        for word in [
            "top", "highest", "best", "most",
            "lowest", "bottom", "ranking",
            "compare", "comparison"
        ]
    )

    # --------------------------------------
    # A. TIME TREND
    # --------------------------------------

    if measure and date_columns:

        if trend_requested or not category:

            chart = create_trend_chart(
                df,
                date_columns[0],
                measure
            )

            if chart:
                charts.append(chart)

    # --------------------------------------
    # B. CATEGORY COMPARISON
    # --------------------------------------

    if measure and category:

        if ranking_requested or not charts:

            if df[category].nunique(dropna=True) <= 50:

                charts.append(
                    create_bar_chart(
                        df,
                        category,
                        measure,
                        question
                    )
                )

    # --------------------------------------
    # C. DISTRIBUTION / DONUT
    # --------------------------------------

    if measure and category and distribution_requested:

        if df[category].nunique(dropna=True) <= 12:

            charts.append(
                create_donut_chart(
                    df,
                    category,
                    measure
                )
            )

    # --------------------------------------
    # D. HISTOGRAM
    # --------------------------------------

    if measure and (
        statistical_requested or not charts
    ):

        charts.append(
            create_distribution_chart(
                df,
                measure
            )
        )

    # --------------------------------------
    # E. SCATTER PLOT
    # --------------------------------------

    if correlation_requested and len(numeric_columns) >= 2:

        charts.append(
            create_scatter_chart(
                df,
                numeric_columns[0],
                numeric_columns[1]
            )
        )

    # --------------------------------------
    # F. CORRELATION HEATMAP
    # --------------------------------------

    if correlation_requested and len(numeric_columns) >= 3:

        charts.append(
            create_correlation_heatmap(
                df,
                numeric_columns
            )
        )

    # --------------------------------------
    # G. FALLBACK FOR OTHER DATA
    # --------------------------------------

    if not charts:

        if measure and category:

            charts.append(
                create_bar_chart(
                    df,
                    category,
                    measure,
                    question
                )
            )

        elif measure:

            charts.append(
                create_distribution_chart(
                    df,
                    measure
                )
            )

        elif category:

            counts = (
                df[category]
                .value_counts()
                .head(15)
                .rename_axis(category)
                .reset_index(name="record_count")
            )

            fig = px.bar(
                counts,
                x="record_count",
                y=category,
                orientation="h",
                color="record_count",
                color_continuous_scale="Viridis",
                title=f"Records by {category}"
            )

            fig.update_layout(
                yaxis={
                    "categoryorder": "total ascending"
                },
                coloraxis_showscale=False
            )

            charts.append(
                create_chart(
                    "Category Frequency",
                    fig,
                    "Shows the number of records in each category."
                )
            )

    # Remove duplicate chart titles and limit dashboard size.
    unique_charts = []
    seen_titles = set()

    for chart in charts:

        if chart["title"] not in seen_titles:

            unique_charts.append(chart)
            seen_titles.add(chart["title"])

    return unique_charts[:4]


# =====================================================
# 12. BACKWARD COMPATIBILITY
# =====================================================

def generate_visualization(df, question=""):
    """
    Existing frontend compatibility.
    Returns the first chart as a Plotly figure.

    Use generate_visualizations() to display multiple charts.
    """

    charts = generate_visualizations(
        question,
        df
    )

    if not charts:
        return None

    return charts[0]["figure"]


# =====================================================
# 13. TESTING
# =====================================================

if __name__ == "__main__":

    sample_data = pd.DataFrame({

        "month": pd.date_range(
            start="2026-01-01",
            periods=8,
            freq="MS"
        ),

        "category": [
            "Beauty",
            "Electronics",
            "Furniture",
            "Fashion",
            "Sports",
            "Health",
            "Books",
            "Technology"
        ],

        "revenue": [
            50000,
            75000,
            30000,
            45000,
            25000,
            60000,
            35000,
            85000
        ],

        "orders": [
            100,
            150,
            80,
            120,
            70,
            130,
            90,
            170
        ]
    })

    test_question = (
        "Compare the top product categories "
        "and show their revenue distribution"
    )

    generated_charts = generate_visualizations(
        test_question,
        sample_data
    )

    print("\nASKMYDATA VISUALIZATION TEST")
    print("=" * 45)

    for chart in generated_charts:

        print("Generated chart:", chart["title"])
        print("Description:", chart["description"])

        chart["figure"].show()

    print("\nTotal charts generated:", len(generated_charts))
    print("Visualization test completed successfully!")
