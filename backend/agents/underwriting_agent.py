from models import LoanApplication, ChatResponse
from services.pdf_service import generate_sanction_letter
from services.crm_service import log_application

class UnderwritingAgent:
    async def process(self, app: LoanApplication) -> ChatResponse:
        # Business Rules
        # Salary > 30,000 AND Credit Score > 750 -> Auto Approve
        
        is_approved = False
        reason = ""
        
        if app.salary > 30000 and app.credit_score > 750:
            is_approved = True
            app.status = "approved"
            reason = "High salary and good credit score."
        else:
            app.status = "manual_review"
            reason = "Does not meet auto-approval criteria (Salary > 30k & Score > 750)."

        # Log to CRM
        log_application(app)

        if is_approved:
            # Generate PDF
            pdf_path = generate_sanction_letter(app)
            app.sanction_letter_path = pdf_path
            
            return ChatResponse(
                response=f"Congratulations! Your {app.loan_type} of ${app.amount} is APPROVED. \nReason: {reason}\n\nYou can download your sanction letter now.",
                session_id=app.session_id,
                action="approve",
                data={"download_url": "/api/download-sanction?session_id=" + app.session_id}
            )
        else:
            return ChatResponse(
                response=f"Your application has been sent for Manual Review. \nReason: {reason}\nOur team will contact you shortly.",
                session_id=app.session_id,
                action="manual_review"
            )
