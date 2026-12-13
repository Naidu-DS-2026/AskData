
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from backend.schema import get_database_schema


# --------------------------------
# 1. Load environment variables
# --------------------------------

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Check your .env file."
    )


# --------------------------------
# 2. Initialize Groq LLM
# --------------------------------

llm = ChatGroq(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    temperature=0
)


# --------------------------------
# 3. Create SQL Prompt
# --------------------------------

prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an expert PostgreSQL SQL developer.

        Your task is to convert natural language questions
        into accurate PostgreSQL SELECT queries.

        DATABASE SCHEMA:
        {schema}

        RULES:

        1. Generate PostgreSQL-compatible SQL only.
        2. Use only existing database tables and columns.
        3. Use correct JOIN conditions.
        4. Never generate INSERT, UPDATE, DELETE,
           DROP, ALTER, CREATE or TRUNCATE statements.
        5. Generate only SELECT or WITH queries.
        6. Never invent table or column names.
        7. Use meaningful column aliases.
        8. Use LIMIT when the user requests top records.
        9. Return only the SQL query.
        10. Do not include Markdown code fences.
        """
    ),

    (
        "human",
        "User question: {question}"
    )

])


# --------------------------------
# 4. Create LangChain
# --------------------------------

sql_chain = prompt | llm | StrOutputParser()


# --------------------------------
# 5. SQL Generation Function
# --------------------------------

def generate_sql(question):

    if not question or not question.strip():
        raise ValueError("Please enter a valid question.")

    # Retrieve PostgreSQL schema
    schema = get_database_schema()

    # Generate SQL using Groq
    generated_sql = sql_chain.invoke({

        "schema": str(schema),

        "question": question

    })

    return generated_sql.strip()


# --------------------------------
# 6. Test SQL Generator
# --------------------------------

if __name__ == "__main__":

    user_question = (
        "Show the top 10 product categories "
        "by total revenue"
    )

    try:

        print("\nUSER QUESTION:")
        print(user_question)

        sql_query = generate_sql(user_question)

        print("\nGENERATED SQL:")
        print(sql_query)

        print("\nSQL GENERATION SUCCESSFUL!")

    except Exception as e:

        print("\nSQL GENERATION FAILED:")
        print(e)
