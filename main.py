import sys
import csv
from graph import build_graph

# === CONFIGURE YOUR STARTUP HERE ===
SELLER_PROFILE = {
    "seller_name": "AutoSDR",
    "seller_description": "An AI-powered outbound tool that researches prospects and writes personalized cold emails automatically.",
    "seller_value_prop": "We eliminate manual research and email writing for sales teams, cutting prospecting time by 80%.",
    "seller_icp": "B2B SaaS startups with a sales team of 2-20 people doing outbound prospecting",
}

def get_initial_state(company_name: str) -> dict:
    return {
        **SELLER_PROFILE,           # ← inject seller context
        "company_name": company_name,
        "company_research": None,
        "contact_name": None,
        "contact_title": None,
        "contact_email": None,
        "email_draft": None,
        "subject_line": None,
        "critic_score": None,
        "critic_feedback": None,
        "rewrite_count": 0,
        "next": None,
        "messages": []
    }

def print_result(result: dict):
    print(f"\n{'='*50}")
    print(f"  FINAL OUTPUT")
    print(f"{'='*50}")
    print(f"Contact  : {result['contact_name']} — {result['contact_title']}")
    print(f"Email    : {result['contact_email']}")
    print(f"Subject  : {result['subject_line']}")
    print(f"Score    : {result['critic_score']}/10")
    print(f"Rewrites : {result['rewrite_count']}")
    print(f"\n--- EMAIL ---\n{result['email_draft']}\n")

def run_single(company_name: str):
    graph = build_graph()
    print(f"\n{'='*50}")
    print(f"  Running SDR agent for: {company_name}")
    print(f"{'='*50}")
    result = graph.invoke(get_initial_state(company_name))
    print_result(result)

def run_batch(csv_path: str):
    graph = build_graph()
    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        companies = [row["company"] for row in reader]

    print(f"\n[BATCH] Running for {len(companies)} companies...")
    results = []
    for company in companies:
        print(f"\nProcessing: {company}")
        result = graph.invoke(get_initial_state(company))
        print_result(result)
        results.append(result)

    with open("results.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "company_name", "contact_name", "contact_title",
            "contact_email", "subject_line", "email_draft", "critic_score"
        ])
        writer.writeheader()
        for r in results:
            writer.writerow({k: r[k] for k in writer.fieldnames})

    print(f"\n[BATCH] Saved to results.csv")

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--batch":
        run_batch(sys.argv[2])
    elif len(sys.argv) == 2:
        run_single(sys.argv[1])
    else:
        run_single("Notion")