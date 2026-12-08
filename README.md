# AI-Powered Project Proposal Review & Improvement Agent

An AI-powered application that reviews employee project proposals against standard guidelines, identifies missing or incomplete requirements, detects inconsistencies, and provides actionable recommendations for improvement.

## Project Overview

The Project Proposal Review Agent helps employees evaluate their project proposals before submitting them for approval.

It accepts two PDF documents:

1. **Standard Guidelines Document** – Contains the rules, requirements, and criteria that a proposal must satisfy.
2. **Employee Project Proposal** – The proposal that needs to be reviewed.

The AI agent analyzes both documents, compares the proposal against each guideline, and generates a structured review report with supporting evidence and recommendations.

Employees can also interact with a chat assistant to ask questions about their uploaded documents and generated review report.

## Key Features

- **PDF Document Upload:** Upload standard guidelines and employee project proposals in PDF format.
- **PDF Text Extraction:** Extract text from PDF documents for analysis.
- **AI-Powered Proposal Review:** Compare proposal content against mandatory guidelines.
- **Requirement Analysis:** Identify missing, partially fulfilled, non-compliant, incorrect, or conflicting information.
- **Evidence-Based Findings:** Provide supporting evidence, explanations, and page references.
- **Structured Review Output:** Validate AI-generated review responses using Pydantic schemas.
- **Proposal Improvement:** Generate recommendations and improved proposal content.
- **Interactive Chat Assistant:** Ask questions about uploaded documents and review results.
- **Conversation History:** Maintain and restore chat history across browser refreshes.
- **Database Persistence:** Store review results, extracted document text, and chat messages in PostgreSQL.
- **Fresh Review Sessions:** Start a new conversation when new documents are uploaded while preserving previous reviews and conversations.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Programming Language | Python |
| Agent Framework | Deep Agents |
| LLM Integration | LangChain |
| Language Model | Groq – `openai/gpt-oss-120b` |
| Output Validation | Pydantic |
| Database | PostgreSQL |
| PDF Processing | PyMuPDF, Tesseract OCR |
| Environment Variables | Python Dotenv |

## Project Architecture

```text
project_proposal_review_agent/
│
├── app.py
├── llm_config.py
├── requirements.txt
│
├── deep_agent/
│   └── deep_agent.py
│
├── chat/
│   └── chat_chain.py
│
├── tools/
│   └── pdf_text_extractor.py
│
├── schemas/
│   └── review_schema.py
│
├── skills/
│   ├── proposal-review/
│   ├── review-report-generation/
│   └── structured-review-output/
│
├── database/
│   ├── database.py
│   ├── models.py
│   ├── crud.py
│   └── init_db.py
│
├── .env
├── .gitignore
└── README.md
```

## Application Workflow

1. Employee uploads the standard guidelines PDF and project proposal PDF.
2. The PDF extraction component extracts document text.
3. The Deep Agent analyzes the guidelines and proposal.
4. The agent identifies requirements and compares them against the proposal.
5. The generated response is validated using Pydantic schemas.
6. The structured review result is stored in PostgreSQL.
7. The employee views the review report and recommendations.
8. The employee can ask follow-up questions through the LangChain chat assistant.
9. Chat messages are saved and retrieved from PostgreSQL.
10. When new documents are uploaded, a fresh review session is started while previous records remain available in the database.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/8341561207/project-proposal-review-agent.git
cd project-proposal-review-agent
```

### 2. Create a Conda Environment

```bash
conda create -n proposal_agent python=3.11
conda activate proposal_agent
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/proposal_review_db
```

Do not commit your `.env` file or expose API keys and database credentials.

### 5. Configure PostgreSQL

Create a PostgreSQL database named:

```sql
CREATE DATABASE proposal_review_db;
```

Initialize the application tables:

```bash
python -m database.init_db
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Database Design

The application uses PostgreSQL to persist application data.

Main tables:

- **reviews:** Stores review results, document filenames, extracted guideline text, extracted proposal text, and overall review status.
- **chat_messages:** Stores employee questions and assistant responses associated with a particular review.

Original uploaded PDF files are processed in memory and are not permanently stored by the application.

## Future Enhancements

- Short-term and long-term conversational memory.
- Review history and previous review selection.
- More advanced document retrieval for large PDFs.
- Enhanced proposal rewriting and document generation.
- User authentication and role-based access control.

## Developer

Developed as an AI Agent Development project using Python, Deep Agents, LangChain, Groq, Streamlit, and PostgreSQL.