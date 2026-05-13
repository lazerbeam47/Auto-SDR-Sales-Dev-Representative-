import os
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_groq import ChatGroq

load_dotenv()

tavily = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def researcher(state) -> dict:
    company = state["company_name"]
    seller_problem = state["seller_value_prop"]

    print(f"[RESEARCHER] Searching for info on {company}...")

    results = tavily.search(
        query=f"{company} company product funding news challenges",
        max_results=5
    )

    snippets = "\n\n".join(r["content"] for r in results["results"])

    summary = llm.invoke([{
        "role": "user",
        "content": f"""Analyze this company and extract information relevant to a specific sales angle.

Company: {company}
Sales angle: {seller_problem}

Sources:
{snippets}

Summarize into 4 sections:
1. What the company does
2. Their ideal customer profile (ICP)
3. Recent news or milestones
4. Specific pain points related to "{seller_problem}" that this company likely has

Focus section 4 entirely on pain points that "{seller_problem}" could solve.
Be concise. Max 200 words total."""
    }])

    print(f"[RESEARCHER] Done.")

    return {
        "company_research": summary.content,
        "messages": [{"role": "researcher", "content": summary.content}]
    }