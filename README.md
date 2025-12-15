# AI-Powered Conversational Loan Processing System

This is a demo-ready prototype for an EY Techathon BFSI use case. It features a conversational AI interface for loan processing, powered by a multi-agent backend.

## Tech Stack

- **Frontend**: React.js, Tailwind CSS (Vite)
- **Backend**: FastAPI (Python), LangChain (Agent Logic)
- **AI**: Mocked Agents (Pluggable with OpenAI/Claude)
- **Services**: PDF Generation (fpdf), Mock CRM Logging

## Prerequisites

- Python 3.8+
- Node.js & npm (Required for Frontend) - [Download Node.js](https://nodejs.org/)

## Setup & Running

### 1. Backend Setup

Navigate to the `backend` directory:
```bash
cd backend
```

Install dependencies:
```bash
python3 -m pip install -r requirements.txt
```

Run the server:
```bash
uvicorn main:app --reload
```
The backend will start at `http://localhost:8000`.

### 2. Frontend Setup

Navigate to the `frontend` directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```
*Note: Ensure you have Node.js installed.*

Run the development server:
```bash
npm run dev
```
The frontend will start at `http://localhost:5173` (typically).

## Features

1.  **Landing Page**: "Apply for Loan" CTA.
2.  **Conversational Interface**: Collects Name, Loan Type, Amount, Salary, Credit Score.
3.  **Multi-Agent Logic**:
    -   **Sales Agent**: Collects data.
    -   **KYC Agent**: Simulates verification (fails if name contains "Fraud").
    -   **Underwriting Agent**: Approves if Salary > 30k & Score > 750.
4.  **Sanction Letter**: Auto-generated PDF download upon approval.
5.  **CRM Logging**: Logs applications to `backend/crm_log.jsonl`.

## Demo Flow

1.  Click "Apply for Loan".
2.  Enter Name (e.g., "John Doe").
3.  Enter Loan Type (e.g., "Home Loan").
4.  Enter Amount (e.g., "50000").
5.  Enter Salary (e.g., "40000").
6.  Enter Credit Score (e.g., "800").
7.  Wait for "Approved" message.
8.  Click "Download Sanction Letter".

## Troubleshooting

-   **Frontend not starting**: Check if `npm` is installed (`npm -v`).
-   **Backend errors**: Ensure all python packages are installed.
