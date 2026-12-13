
import pandas as pd

from backend.chat_storage import (
    save_analysis,
    get_chat_history,
    get_analysis
)

# Sample question and results
question = "What are the top 3 product categories?"
sql = "SELECT * FROM products LIMIT 3;"

df = pd.DataFrame({
    "category": ["Beauty", "Furniture", "Sports"],
    "revenue": [15000, 12000, 9000]
})

analysis = {
    "total_rows": 3,
    "total_columns": 2
}

insights = "Beauty has the highest revenue in this sample."

# Save analysis
conversation_id = save_analysis(
    question, sql, df, analysis, insights
)

print("Saved successfully!")
print("Conversation ID:", conversation_id)

# Retrieve saved analysis
saved = get_analysis(conversation_id)

print("\nRetrieved Question:", saved["user_question"])
print("\nRetrieved Results:")
print(saved["query_results"])

# Retrieve sidebar history
history = get_chat_history()

print("\nTotal saved conversations:", len(history))
