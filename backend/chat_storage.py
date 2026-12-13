
import json
import uuid
import math

from decimal import Decimal
from datetime import datetime, date

import numpy as np
import pandas as pd

from sqlalchemy import text

from backend.database import engine


# =====================================================
# CONVERT VALUES INTO JSON-SAFE FORMAT
# =====================================================

def make_json_safe(value):

    if value is None:
        return None

    # Decimal values from PostgreSQL
    if isinstance(value, Decimal):
        return float(value)

    # Dictionary
    if isinstance(value, dict):
        return {
            str(k): make_json_safe(v)
            for k, v in value.items()
        }

    # List and tuple
    if isinstance(value, (list, tuple)):
        return [
            make_json_safe(v)
            for v in value
        ]

    # NumPy values
    if isinstance(value, np.generic):
        return make_json_safe(value.item())

    # Date and datetime
    if isinstance(value, (datetime, date, pd.Timestamp)):
        return value.isoformat()

    # Pandas missing values
    if pd.isna(value):
        return None

    # Float infinity and NaN
    if isinstance(value, float) and not math.isfinite(value):
        return None

    return value


# =====================================================
# SAVE ANALYSIS
# =====================================================

def save_analysis(question, sql, df, analysis, insights):

    conversation_id = str(uuid.uuid4())

    # Convert DataFrame into JSON-safe records
    records = json.loads(
        df.to_json(
            orient="records",
            date_format="iso"
        )
    )

    # Convert analysis dictionary
    safe_analysis = make_json_safe(analysis)

    query_results_json = json.dumps(
        records,
        allow_nan=False
    )

    analysis_json = json.dumps(
        safe_analysis,
        allow_nan=False
    )

    insert_query = text("""
        INSERT INTO chat_history (
            conversation_id,
            user_question,
            generated_sql,
            query_results,
            analysis,
            business_insights
        )
        VALUES (
            :conversation_id,
            :user_question,
            :generated_sql,
            CAST(:query_results AS JSONB),
            CAST(:analysis AS JSONB),
            :business_insights
        )
    """)

    with engine.begin() as connection:

        connection.execute(
            insert_query,
            {
                "conversation_id": conversation_id,
                "user_question": question,
                "generated_sql": sql,
                "query_results": query_results_json,
                "analysis": analysis_json,
                "business_insights": insights
            }
        )

    return conversation_id


# =====================================================
# GET CHAT HISTORY
# =====================================================

def get_chat_history(limit=100):

    query = text("""
        SELECT
            conversation_id::text AS conversation_id,
            user_question,
            created_at
        FROM chat_history
        ORDER BY created_at DESC
        LIMIT :limit
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {"limit": limit}
        )

        return [
            dict(row._mapping)
            for row in result
        ]


# =====================================================
# GET COMPLETE SAVED ANALYSIS
# =====================================================

def get_analysis(conversation_id):

    query = text("""
        SELECT
            conversation_id::text AS conversation_id,
            user_question,
            generated_sql,
            query_results,
            analysis,
            business_insights,
            created_at
        FROM chat_history
        WHERE conversation_id = :conversation_id
    """)

    with engine.connect() as connection:

        result = connection.execute(
            query,
            {"conversation_id": conversation_id}
        ).mappings().first()

    if result is None:
        return None

    saved = dict(result)

    saved["query_results"] = pd.DataFrame(
        saved["query_results"] or []
    )

    return saved
