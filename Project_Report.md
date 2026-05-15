# PROJECT REPORT  
## Resume Analysis Platform (AI Domain)

---

# 1. Candidate & Program Details

| Field | Details |
|------|--------|
| Candidate Name | Manish Pandey |
| Email | mkrule049@gmail.com |
| Contact Number | 9044043477 |
| Company | MetaUpSpace |
| Program Name | Industry Ready Developer Program (IRDP) |
| Domain | AI Development |
| Project Title | Resume Analysis |
| Mentor Name | Abhishek Kumar & Manmath Tewari |
| Submission Date | 13/05/2026 |

---

# 2. Executive Summary

The Resume Analysis platform is an AI-powered hiring assistance system developed to simplify and automate the resume screening process for recruiters and hiring teams. Traditional hiring processes require recruiters to manually review hundreds of resumes, which is time-consuming and inefficient. This system solves that problem by using Artificial Intelligence, Semantic Search, and Retrieval-Augmented Generation (RAG) to analyze resumes intelligently.

The platform allows recruiters to upload candidate resumes in PDF format and compare them against job requirements. The AI model evaluates the candidate’s skills, experience, education, certifications, and projects to generate a detailed hiring analysis report with percentage matching and hiring recommendations.

The system is designed mainly for recruiters, HR teams, and hiring agencies. Technologies such as Streamlit, LangChain, HuggingFace Embeddings, ChromaDB, and Groq LLM are used to build the platform.

The final outcome is a lightweight, production-ready AI SaaS application capable of automating resume screening and improving recruitment efficiency.

---

# 3. Problem Statement

In modern recruitment systems, recruiters receive a large number of resumes for a single job opening. Manually reviewing and filtering resumes consumes significant time and resources. Traditional filtering methods are often inaccurate because they rely heavily on keyword matching instead of understanding the actual context of candidate profiles.

The Resume Analysis system solves this problem by using AI-powered semantic understanding to evaluate resumes based on job requirements. The platform helps recruiters quickly identify suitable candidates, reduce manual effort, and improve hiring accuracy.

---

# 4. Solution Overview

The system provides an AI-driven resume screening platform where recruiters can upload candidate resumes and analyze them against specific job requirements.

### System Functionality
- Resume upload in PDF format
- Resume parsing and chunking
- AI-powered semantic search
- Candidate-job matching
- Resume-based chatbot
- Hiring recommendation generation

### User Roles
- Recruiter / HR
- Hiring Manager

### Key Workflows
1. Recruiter uploads resume
2. Resume is processed and embedded
3. Job requirements are entered
4. AI analyzes resume
5. Matching report is generated
6. Recruiter can chat with resume data

The platform uses Retrieval-Augmented Generation (RAG) architecture for contextual understanding of resumes.

---

# 5. Objectives

- Automate resume screening process
- Reduce recruiter workload
- Improve hiring accuracy
- Generate AI-based candidate analysis
- Enable semantic resume search
- Provide real-time candidate insights
- Build a production-ready AI SaaS platform

---

# 6. Technology Stack

| Layer | Technology Used |
|------|----------------|
| Framework | LangChain |
| Library | HuggingFace |
| Models | Groq LLM (Llama 3.1 8B Instant) |
| Frontend | Streamlit |
| Backend | Python |
| Database | ChromaDB |
| Deployment | Streamlit Cloud |

| Other Tools | dotenv, PyPDFLoader |

---

# 7. System Architecture

## 7.1 Project Folder Structure

```bash
Resume-Analysis/
│
├── app.py
├── requirements.txt
├── .env
├── chroma_db/
├── temp_resume.pdf
└── README.md
```

---

## 7.2 Application Flow

```text
Resume Upload
      ↓
PDF Parsing
      ↓
Text Chunking
      ↓
Embeddings Generation
      ↓
Vector Database Storage
      ↓
Semantic Retrieval
      ↓
Groq LLM Processing
      ↓
AI Analysis Report
```

---

# 20. Appendix

- Project Screenshots

- [AI Action Mode](Assets/AI%20Action%20Mode.png)
- [Candidate Analysis](Assets/Candidate%20Analysis.png)
- [Chat with Resume](Assets/Chat%20with%20Resume.png)
- [Dashboard](Assets/Dashboard.png)

- Architecture Diagram

```mermaid
flowchart TD
      U[Recruiter and Hiring Team]

      subgraph APP[Application Layer]
            UI[Streamlit Web Interface]
            ORCH[LangChain Orchestration]
      end

      subgraph AI[AI Processing Layer]
            INGEST[Resume Ingestion and Parsing]
            RETRIEVE[Semantic Retrieval]
            LLM[Groq LLM Analysis and Reasoning]
      end

      subgraph DATA[Data Layer]
            VDB[(ChromaDB Vector Store)]
      end

      subgraph OUT[Output Layer]
            ANALYSIS[Candidate Analysis Report]
            CHAT[Resume Chat Responses]
            ACTIONS[Action Mode Results]
      end

      U --> UI
      UI --> ORCH
      ORCH --> INGEST
      INGEST --> VDB
      ORCH --> RETRIEVE
      RETRIEVE --> VDB
      RETRIEVE --> LLM
      LLM --> ANALYSIS
      LLM --> CHAT
      ORCH --> ACTIONS
```

- API Documentation
- Demo Video
- [Demo Video](https://drive.google.com/file/d/1bCJmfkkLzDAfOnTEl9JyQks9L4-iwYuX/view?usp=sharing)

- GitHub Repository
- [GitHub Repository](https://github.com/IndustryReadyDeveloperProgram/AI-Submissions.git)