from models import LoanApplication, ChatResponse
import re

class SalesAgent:
    async def process(self, app: LoanApplication, message: str) -> ChatResponse:
        # Simple state machine for data collection
        # In a real app, this would use an LLM to extract entities
        
        msg_lower = message.lower()

        if not app.name:
            if "name is" in msg_lower:
                app.name = message.split("name is")[-1].strip()
            elif len(message.split()) < 4: # Assume short message is name if asked
                app.name = message.strip()
            else:
                return ChatResponse(response="Welcome to EY Loan Bot! To start, please tell me your full name.", session_id=app.session_id)
            
            return ChatResponse(response=f"Nice to meet you, {app.name}. What type of loan are you looking for? (Home or Personal)", session_id=app.session_id)

        if not app.loan_type:
            if "home" in msg_lower:
                app.loan_type = "Home Loan"
            elif "personal" in msg_lower:
                app.loan_type = "Personal Loan"
            else:
                return ChatResponse(response="I can help with Home or Personal loans. Which one are you interested in?", session_id=app.session_id)
            
            return ChatResponse(response=f"Great, a {app.loan_type}. How much amount do you need?", session_id=app.session_id)

        if not app.amount:
            amount = self._extract_number(message)
            if amount:
                app.amount = float(amount)
                return ChatResponse(response="Got it. What is your monthly salary?", session_id=app.session_id)
            else:
                return ChatResponse(response="Please specify the amount in numbers (e.g., 50000).", session_id=app.session_id)

        if not app.salary:
            salary = self._extract_number(message)
            if salary:
                app.salary = float(salary)
                return ChatResponse(response="Thanks. Finally, what is your current credit score?", session_id=app.session_id)
            else:
                return ChatResponse(response="Please specify your salary in numbers.", session_id=app.session_id)

        if not app.credit_score:
            score = self._extract_number(message)
            if score:
                app.credit_score = int(score)
                return ChatResponse(response="Thank you! I have all the details. Verifying your KYC now...", session_id=app.session_id)
            else:
                return ChatResponse(response="Please provide a valid credit score (e.g., 750).", session_id=app.session_id)

        return ChatResponse(response="Processing...", session_id=app.session_id)

    def _extract_number(self, text: str) -> float:
        # Simple regex to extract number
        import re
        numbers = re.findall(r'\d+', text.replace(',', ''))
        if numbers:
            return float(numbers[0])
        return None
