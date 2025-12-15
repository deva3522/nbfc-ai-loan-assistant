from fpdf import FPDF
from models import LoanApplication
import os

def generate_sanction_letter(app: LoanApplication) -> str:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    # Header
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Loan Sanction Letter", ln=1, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Date: 2024-10-27", ln=1)
    pdf.cell(200, 10, txt=f"To: {app.name}", ln=1)
    pdf.ln(10)
    
    pdf.multi_cell(0, 10, txt=f"Dear {app.name},\n\nWe are pleased to inform you that your application for a {app.loan_type} has been APPROVED based on your credit profile.\n\nDetails:\n- Amount: ${app.amount}\n- Status: Approved\n\nThis is a computer-generated letter.")
    
    pdf.ln(20)
    pdf.cell(200, 10, txt="Authorized Signatory", ln=1)
    pdf.cell(200, 10, txt="EY Techathon Bank", ln=1)
    
    # Ensure directory exists
    os.makedirs("generated_pdfs", exist_ok=True)
    filename = f"generated_pdfs/sanction_{app.session_id}.pdf"
    pdf.output(filename)
    
    return filename
