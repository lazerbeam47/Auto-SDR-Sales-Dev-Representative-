import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

def email_writer(state) -> dict:
    rewrite_count = state.get("rewrite_count", 0)
    feedback = state.get("critic_feedback", "")

    print(f"[EMAIL WRITER] Writing email (rewrite #{rewrite_count})...")
    if feedback:
        print(f"[EMAIL WRITER] Addressing feedback: {feedback}")

    feedback_section = (
        f"\n\nPrevious draft was rejected. Fix these issues:\n{feedback}"
        if feedback else ""
    )

    prompt = f"""Write a cold outreach email from a startup to a prospect.

SENDER (the startup):
- Name: {state['seller_name']}
- What we do: {state['seller_description']}
- Pain we solve: {state['seller_value_prop']}
- Our ICP: {state['seller_icp']}

RECIPIENT:
- Name: {state['contact_name']}, {state['contact_title']} at {state['company_name']}

RESEARCH ABOUT RECIPIENT'S COMPANY:
{state['company_research']}
{feedback_section}

Write the email following these rules:
- Max 4 sentences, under 80 words
- Open with ONE specific insight from the research that shows you did your homework
- Connect their specific pain point to what {state['seller_name']} solves
- One clear CTA: 15-min call, suggest two specific days
- Sound human — no buzzwords, no "I hope this finds you well"
- Sign off as the {state['seller_name']} team

Return ONLY the email body. No subject line. No commentary."""

    response = llm.invoke([{"role": "user", "content": prompt}])
    draft = response.content.strip()

    print(f"[EMAIL WRITER] Draft written ({len(draft.split())} words)")

    return {
        "email_draft": draft,
        "rewrite_count": rewrite_count + 1,
        "critic_score": None,
        "critic_feedback": None,
        "messages": [{"role": "writer", "content": draft}]
    }