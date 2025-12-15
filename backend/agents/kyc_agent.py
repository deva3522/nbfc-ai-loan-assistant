from models import LoanApplication, ChatResponse
import asyncio

class KYCAgent:
    async def process(self, app: LoanApplication) -> ChatResponse:
        # Simulate API latency
        # await asyncio.sleep(1) 
        
        # Mock Logic: Always verify for demo unless name is "Fraud"
        if app.name and "fraud" in app.name.lower():
            app.status = "rejected"
            return ChatResponse(
                response="KYC Verification Failed. Identity could not be verified.",
                session_id=app.session_id,
                action="reject"
            )
        
        app.kyc_verified = True
        app.status = "underwriting"
        return ChatResponse(
            response="KYC Verified Successfully! ✅\nAnalyzing your credit profile...",
            session_id=app.session_id,
            action="kyc_passed"
        )
