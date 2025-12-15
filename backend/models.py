from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class ChatRequest(BaseModel):
    message: str
    session_id: str

class ChatResponse(BaseModel):
    response: str
    session_id: str
    action: Optional[str] = None  # e.g., "approve", "reject", "ask_details"
    data: Optional[Dict[str, Any]] = None

class LoanApplication(BaseModel):
    session_id: str
    name: Optional[str] = None
    loan_type: Optional[str] = None
    amount: Optional[float] = None
    salary: Optional[float] = None
    credit_score: Optional[int] = None
    status: str = "in_progress" # in_progress, kyc_pending, underwriting, approved, rejected
    kyc_verified: bool = False
    sanction_letter_path: Optional[str] = None
