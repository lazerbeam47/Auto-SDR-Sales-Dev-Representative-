import os
import json
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def critic(state) -> dict:
    rewrite_count = state.get("rewrite_count", 0)
    print(f"[CRITIC] Scoring email (rewrite #{rewrite_count})...")

    prompt = f"""Score this cold sales email strictly from 1 to 10.

Email:
{state['email_draft']}

Score on these criteria:
- Personalization: does it reference something specific about the company? (not generic)
- Brevity: is it under 100 words?
- Value prop: is it clear what problem is being solved?
- Tone: does it sound human, not robotic or salesy?
- CTA: is there a specific, easy call to action?

Scoring guide:
- 8-10: ready to send
- 6-7: minor issues, borderline
- 1-5: needs rewrite

Respond ONLY as valid JSON, no markdown, no explanation:
{{"score": 7, "feedback": "specific issues to fix, or empty string if score >= 8"}}"""

    response = llm.invoke([{"role": "user", "content": prompt}])

    try:
        # Strip markdown fences if model adds them
        raw = response.content.strip().replace("```json", "").replace("```", "").strip()
        result = json.loads(raw)
        score = int(result["score"])
        feedback = result.get("feedback", "")
    except Exception as e:
        print(f"[CRITIC] Parse error: {e}. Defaulting to score 5.")
        score = 5
        feedback = "Could not parse critique. Rewrite to be more concise and specific."

    print(f"[CRITIC] Score: {score}/10 — {feedback or 'Looks good!'}")

    return {
        "critic_score": score,
        "critic_feedback": feedback,
        "messages": [{"role": "critic", "content": f"Score: {score} | {feedback}"}]
    }