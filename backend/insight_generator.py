
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from backend.sql_generator import llm


prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a Senior Business Intelligence Analyst.

        Your audience includes business managers,
        executives and non-technical stakeholders.

        Explain every result in simple, clear English.

        Avoid complicated technical terminology.

        STRICTLY FOLLOW THIS STRUCTURE:

        ## 1. Executive Summary

        Explain the overall result in 2-3 simple sentences.

        ## 2. Key Findings

        Provide important observations as bullet points.
        Include actual numbers and comparisons.

        ## 3. What Does This Mean for the Business?

        Explain why these findings matter to management.

        ## 4. Recommendations

        Provide 3-5 specific, actionable recommendations
        in numbered bullet points.

        Explain what management should do and why.

        ## 5. Important Limitations

        Mention missing information or limitations
        that affect interpretation.

        STRICT RULES:

        - Use only the supplied query results.
        - Never invent numbers.
        - Never invent business reasons.
        - Do not claim causation from correlation.
        - Clearly distinguish facts from suggestions.
        - If the results are insufficient, say so.
        - Keep explanations concise and understandable.
        - Use simple professional language.
        """
    ),

    (
        "human",
        """
        BUSINESS QUESTION:
        {question}

        GENERATED SQL:
        {sql}

        ACTUAL QUERY RESULTS:
        {results}

        STATISTICAL ANALYSIS:
        {analysis}

        Explain the results to a non-technical business manager.
        """
    )

])


insight_chain = prompt | llm | StrOutputParser()


def generate_insights(question, sql, df, analysis):

    if df.empty:

        return "No records found. Business analysis is unavailable."

    results = df.head(50).to_string(index=False)

    insights = insight_chain.invoke({

        "question": question,
        "sql": sql,
        "results": results,
        "analysis": str(analysis)

    })

    return insights.strip()


if __name__ == "__main__":

    print("Business Insight Generator ready!")
