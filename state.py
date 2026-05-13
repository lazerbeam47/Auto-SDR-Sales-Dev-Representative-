from typing import TypedDict, Annotated, Optional
import operator

class SDRState(TypedDict):
    # === SELLER (the startup using this tool) ===
    seller_name: str
    seller_description: str       # what they do in 1-2 sentences
    seller_value_prop: str        # what pain they solve
    seller_icp: str               # who they sell to

    # === TARGET (the company being prospected) ===
    company_name: str
    company_research: Optional[str]
    contact_name: Optional[str]
    contact_title: Optional[str]
    contact_email: Optional[str]
    email_draft: Optional[str]
    subject_line: Optional[str]
    critic_score: Optional[int]
    critic_feedback: Optional[str]
    rewrite_count: int
    next: Optional[str]
    messages: Annotated[list, operator.add]