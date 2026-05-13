from state import SDRState

def supervisor(state: SDRState) -> dict:
    print(f"\n[SUPERVISOR] Deciding next step...")

    if not state.get("company_research"):
        print("[SUPERVISOR] → research")
        return {"next": "research"}

    if not state.get("contact_email"):
        print("[SUPERVISOR] → contact")
        return {"next": "contact"}

    if not state.get("email_draft"):
        print("[SUPERVISOR] → write")
        return {"next": "write"}

    if state.get("critic_score") is None:
        print("[SUPERVISOR] → critique")
        return {"next": "critique"}

    if state["critic_score"] >= 7:
        if not state.get("subject_line"):      # ← new
            print("[SUPERVISOR] → subject")
            return {"next": "subject"}
        print("[SUPERVISOR] → FINISH")
        return {"next": "FINISH"}

    if state.get("rewrite_count", 0) >= 3:
        if not state.get("subject_line"):      # ← new
            print("[SUPERVISOR] → subject")
            return {"next": "subject"}
        print("[SUPERVISOR] → FINISH (max rewrites)")
        return {"next": "FINISH"}

    print("[SUPERVISOR] → write (rewrite)")
    return {"next": "write"}
