import os
import requests
from dotenv import load_dotenv

load_dotenv()

def contact_finder(state) -> dict:
    company = state["company_name"]
    print(f"[CONTACT FINDER] Looking up decision maker at {company}...")

    api_key = os.environ.get("APOLLO_API_KEY", "")

    try:
        response = requests.post(
            "https://api.apollo.io/v1/mixed_people/search",
            headers={"x-api-key": api_key, "Content-Type": "application/json"},
            json={
                "q_organization_name": company,
                "person_titles": [
                    "CEO", "CTO", "VP of Sales",
                    "Head of Growth", "Founder"
                ],
                "per_page": 1
            },
            timeout=10
        )

        people = response.json().get("people", [])

        if people:
            p = people[0]
            name = p.get("name", "Founder")
            title = p.get("title", "CEO")
            email = p.get("email") or f"hello@{company.lower().replace(' ', '')}.com"

            print(f"[CONTACT FINDER] Found: {name} — {title} — {email}")
            return {
                "contact_name": name,
                "contact_title": title,
                "contact_email": email,
                "messages": [{"role": "contact_finder", "content": f"Found {name}, {title}"}]
            }

    except Exception as e:
        print(f"[CONTACT FINDER] Apollo error: {e}. Using fallback.")

    # Fallback if Apollo fails or no results
    fallback_name = "Founder"
    fallback_title = "CEO"
    fallback_email = f"hello@{company.lower().replace(' ', '')}.com"

    print(f"[CONTACT FINDER] Using fallback: {fallback_name} at {fallback_email}")
    return {
        "contact_name": fallback_name,
        "contact_title": fallback_title,
        "contact_email": fallback_email,
        "messages": [{"role": "contact_finder", "content": f"Fallback contact used for {company}"}]
    }