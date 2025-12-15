from typing import Dict, Any
from models import LoanApplication, ChatResponse
from .sales_agent import SalesAgent
from .kyc_agent import KYCAgent
from .underwriting_agent import UnderwritingAgent
import uuid

# In-memory storage for demo purposes
applications: Dict[str, LoanApplication] = {}

class MasterAgent:
    def __init__(self):
        self.sales_agent = SalesAgent()
        self.kyc_agent = KYCAgent()
        self.underwriting_agent = UnderwritingAgent()

    async def process_message(self, session_id: str, message: str) -> ChatResponse:
        if session_id not in applications:
            applications[session_id] = LoanApplication(session_id=session_id)
        
        app = applications[session_id]
        
        # 1. Sales / Data Collection Phase
        if not (app.name and app.loan_type and app.amount and app.salary and app.credit_score):
            return await self.sales_agent.process(app, message)
        
        # 2. KYC Phase
        if not app.kyc_verified:
            return await self.kyc_agent.process(app)
            
        # 3. Underwriting Phase
        if app.status not in ["approved", "rejected"]:
            return await self.underwriting_agent.process(app)
            
        return ChatResponse(
            response="Your application has already been processed. Status: " + app.status,
            session_id=session_id,
            action="completed"
        )

    def get_application(self, session_id: str) -> LoanApplication:
        return applications.get(session_id)
