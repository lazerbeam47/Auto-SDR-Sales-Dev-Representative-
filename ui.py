import streamlit as st
from graph import build_graph
from state import SDRState

st.set_page_config(page_title="Auto SDR", page_icon="🤖", layout="centered")

st.title("🤖 Autonomous SDR Agent")
st.caption("Researches a company, finds a contact, writes and refines a cold email.")

company = st.text_input("Company name", placeholder="e.g. Notion, Linear, Vercel")
run_btn = st.button("Run SDR Agent", type="primary", disabled=not company)

AGENTS = ["researcher", "contact_finder", "email_writer", "critic", "subject_writer"]

AGENT_LABELS = {
    "researcher":      "🔍 Researching company",
    "contact_finder":  "👤 Finding contact",
    "email_writer":    "✍️  Writing email",
    "critic":          "🧐 Critiquing email",
    "subject_writer":  "📧 Writing subject line",
}

if run_btn:
    graph = build_graph()

    initial_state = {
        "company_name": company,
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

    # Status section
    st.markdown("### Agent Progress")
    status_slots = {
        agent: st.empty() for agent in AGENTS
    }

    # Initialize all as waiting
    for agent, slot in status_slots.items():
        slot.markdown(f"⬜ {AGENT_LABELS[agent]}")

    node_to_agent = {
        "research":  "researcher",
        "contact":   "contact_finder",
        "write":     "email_writer",
        "critique":  "critic",
        "subject":   "subject_writer",
    }

    result = None
    active_agents = set()

    # Stream the graph and update UI live
    for chunk in graph.stream(initial_state, stream_mode="updates"):
        for node_name, node_output in chunk.items():
            if node_name == "supervisor":
                continue

            agent_key = node_to_agent.get(node_name)
            if not agent_key:
                continue

            active_agents.add(agent_key)

            # Update statuses
            for agent, slot in status_slots.items():
                if agent == agent_key:
                    slot.markdown(f"✅ {AGENT_LABELS[agent]}")
                elif agent in active_agents:
                    slot.markdown(f"✅ {AGENT_LABELS[agent]}")
                else:
                    slot.markdown(f"⬜ {AGENT_LABELS[agent]}")

            result = node_output

    # Get final state
    final = graph.invoke(initial_state) if result is None else None

    # Use streamed result
    st.markdown("---")
    st.markdown("### 📬 Result")

    # Re-run to get full final state (streaming gives partial)
    final_state = graph.invoke({
        "company_name": company,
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
    })

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Critic Score", f"{final_state['critic_score']}/10")
    with col2:
        st.metric("Rewrites", final_state['rewrite_count'])

    st.markdown(f"**Contact:** {final_state['contact_name']} — {final_state['contact_title']}")
    st.markdown(f"**Email:** {final_state['contact_email']}")
    st.markdown(f"**Subject:** `{final_state['subject_line']}`")

    st.markdown("#### Email Draft")
    st.info(final_state['email_draft'])

    st.markdown("#### Research Summary")
    with st.expander("View company research"):
        st.write(final_state['company_research'])