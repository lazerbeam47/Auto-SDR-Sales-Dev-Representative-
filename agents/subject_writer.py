import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)

def subject_writer(state) -> dict:
    print(f"[SUBJECT WRITER] Writing subject line...")

    prompt = f"""Write 3 cold email subject lines for this email.

Recipient: {state['contact_name']}, {state['contact_title']} at {state['company_name']}
Email body:
{state['email_draft']}

Rules:
- Max 8 words each
- No clickbait, no ALL CAPS, no exclamation marks
- Should feel personal, not mass-blast
- Reference something specific about the company or recipient

Return ONLY a numbered list of 3 subject lines, nothing else."""

    response = llm.invoke([{"role": "user", "content": prompt}])
    subjects = response.content.strip()

    # Pick the first one as default
    first = subjects.split("\n")[0].strip()
    # Remove leading "1. " or "1) "
    for prefix in ["1. ", "1) ", "1."]:
        if first.startswith(prefix):
            first = first[len(prefix):]

    print(f"[SUBJECT WRITER] Subject: {first}")

    return {
        "subject_line": first,
        "messages": [{"role": "subject_writer", "content": subjects}]
    }