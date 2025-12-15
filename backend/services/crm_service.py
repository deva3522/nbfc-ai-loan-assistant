from models import LoanApplication
import json
from datetime import datetime

def log_application(app: LoanApplication):
    data = app.dict()
    data['timestamp'] = datetime.now().isoformat()
    
    # Log to console
    print(f"[CRM LOG] New Application Processed: {json.dumps(data, indent=2)}")
    
    # Log to file
    with open("crm_log.jsonl", "a") as f:
        f.write(json.dumps(data) + "\n")
