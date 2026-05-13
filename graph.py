from langgraph.graph import StateGraph, END
from state import SDRState
from agents.supervisor import supervisor
from agents.researcher import researcher
from agents.contact_finder import contact_finder
from agents.email_writer import email_writer
from agents.critic import critic
from agents.subject_writer import subject_writer

def build_graph():
    builder = StateGraph(SDRState)

    builder.add_node("supervisor", supervisor)
    builder.add_node("research", researcher)
    builder.add_node("contact", contact_finder)
    builder.add_node("write", email_writer)
    builder.add_node("critique", critic)
    builder.add_node("subject", subject_writer)
    builder.set_entry_point("supervisor")

    builder.add_conditional_edges(
        "supervisor",
        lambda s: s["next"],
        {
            "research":  "research",
            "contact":   "contact",
            "write":     "write",
            "critique":  "critique",
            "subject":   "subject",
            "FINISH":    END,
        }
    )

    builder.add_edge("research",  "supervisor")
    builder.add_edge("contact",   "supervisor")
    builder.add_edge("write",     "supervisor")
    builder.add_edge("critique",  "supervisor")
    builder.add_edge("subject",   "supervisor")

    return builder.compile()