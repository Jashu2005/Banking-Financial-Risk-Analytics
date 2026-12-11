import ollama
import json

MODEL_NAME = "llama3.2:3b"


def ask_ollama(prompt):

    try:

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:

        return f"AI Service Error: {str(e)}"


# ------------------------------------------------------
# Executive Summary
# ------------------------------------------------------

def generate_executive_summary(context):

    prompt = f"""
You are a Banking Risk Analytics Assistant.

Use ONLY the supplied data.

Do NOT invent numbers.

Financial Summary:

{json.dumps(context, indent=4)}

Generate a management summary covering:

1. Portfolio Overview
2. Loan Performance
3. Repayment Position
4. Outstanding Amount Review
5. Management Focus Areas

Keep it professional and concise.
"""

    return ask_ollama(prompt)


# ------------------------------------------------------
# Natural Language Q&A
# ------------------------------------------------------

def answer_manager_question(
    question,
    context
):

    prompt = f"""
You are a banking analyst assistant.

Use ONLY the supplied summary.

Financial Summary:

{json.dumps(context, indent=4)}

Manager Question:

{question}

Rules:

- Do not invent facts.
- If information is unavailable,
  say so clearly.
- Use only supplied figures.
"""

    return ask_ollama(prompt)


# ------------------------------------------------------
# Insights & Recommendations
# ------------------------------------------------------

def generate_insights_and_recommendations(
    context
):

    prompt = f"""
You are a banking performance analyst.

Financial Results:

{json.dumps(context, indent=4)}

Generate:

1. Five business insights
2. Five recommendations

Rules:

- Base insights only on supplied data.
- Do not invent figures.
- Separate facts from recommendations.
- Do not claim certainty about causes.
"""

    return ask_ollama(prompt)


# ------------------------------------------------------
# Branch Review
# ------------------------------------------------------

def branch_analysis_ai(branch_summary):

    prompt = f"""
Review this branch performance data.

{branch_summary.to_string()}

Provide:

1. Strongest Branch
2. Weakest Branch
3. Areas requiring review
4. Management recommendations

Keep response concise.
"""

    return ask_ollama(prompt)


# ------------------------------------------------------
# Loan Category Review
# ------------------------------------------------------

def loan_category_analysis_ai(
    loan_category_summary
):

    prompt = f"""
Review these loan category results.

{loan_category_summary.to_string()}

Explain:

1. Largest category
2. Portfolio concentration
3. Potential risks
4. Suggested actions
"""

    return ask_ollama(prompt)