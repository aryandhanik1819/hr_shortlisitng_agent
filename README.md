# AI HR Resume Shortlisting Agent

## Project Overview

The AI HR Resume Shortlisting Agent is an AI-powered recruitment assistant designed to help HR teams efficiently evaluate and rank candidates based on a given Job Description (JD).

The system accepts a Job Description and multiple candidate resumes in PDF format, extracts resume content, performs semantic similarity matching, generates rubric-based scores, and produces a ranked shortlist report.

This project was developed as part of the AI Enablement Internship Task.

---

# Features

* Upload Job Description
* Upload Multiple Resume PDFs
* Resume Text Extraction
* Semantic Similarity Matching
* Rubric-Based Candidate Scoring
* Candidate Ranking System
* Downloadable CSV Shortlist Report
* Interactive Streamlit Dashboard
* Human-Readable Candidate Evaluation
* Security Mitigation Documentation

---

# Problem Statement

HR teams often receive hundreds of resumes for a single role. Manual screening is time-consuming, inconsistent, and prone to bias.

This AI-based shortlisting system automates the initial screening process by:

* Understanding job requirements
* Parsing candidate resumes
* Measuring candidate-job alignment
* Generating transparent scoring
* Producing ranked candidate recommendations

The system helps recruiters reduce screening time while maintaining consistent evaluation criteria.

---

# Tech Stack

| Component                  | Technology Used                    |
| -------------------------- | ---------------------------------- |
| Frontend/UI                | Streamlit                          |
| Programming Language       | Python                             |
| Resume Parsing             | PyPDF2                             |
| Embeddings Model           | Sentence Transformers              |
| Similarity Engine          | Cosine Similarity                  |
| Data Handling              | Pandas                             |
| Machine Learning Libraries | scikit-learn                       |
| Report Generation          | CSV Export                         |
| Environment Management     | Python Virtual Environment (.venv) |

---

# Architecture Overview

## Workflow

1. HR uploads Job Description
2. HR uploads candidate resumes
3. Resume parser extracts text from PDFs
4. Embedding model converts text into vectors
5. Cosine similarity computes semantic match
6. Rubric-based scoring system evaluates resumes
7. Candidates are ranked by total score
8. Downloadable shortlist report is generated

---

# Project Structure

```bash
hr_shortlisting_agent/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── resumes/
├── outputs/
│
├── utils/
│   ├── parser.py
│   ├── embeddings.py
│   ├── scorer.py
│   └── report.py
```

---

# Installation & Setup

## Step 1: Clone Repository

```bash
git clone <your-github-repo-link>
cd hr_shortlisting_agent
```

## Step 2: Create Virtual Environment

```bash
python -m venv .venv
```

## Step 3: Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 5: Run Application

```bash
streamlit run app.py
```

---

# How the Scoring Works

The system uses semantic similarity between the Job Description and candidate resumes.

The similarity score is converted into weighted rubric scores across the following dimensions:

| Dimension            | Weight |
| -------------------- | ------ |
| Skills Match         | 30%    |
| Experience Relevance | 25%    |
| Education            | 15%    |
| Projects             | 20%    |
| Communication        | 10%    |

The weighted total score is used to rank candidates.

---

# Sample Workflow

1. Enter Job Description
2. Upload candidate resumes
3. Click “Evaluate Candidates”
4. View ranked candidate list
5. Download shortlist report

---

# Security Mitigations

## Prompt Injection

* Controlled scoring pipeline implemented
* No direct prompt execution from user input
* Input validation used

## Data Privacy

* Resume files processed locally
* No external storage of personal information
* Candidate data remains on local machine

## API Key Protection

* Sensitive credentials stored in `.env`
* `.env` excluded using `.gitignore`
* No hardcoded secrets in source code

## Hallucination Reduction

* Embedding-based semantic similarity used
* Deterministic scoring pipeline implemented
* Transparent rubric-based evaluation provided

## Human-in-the-Loop

* HR users can manually review candidate rankings
* Final hiring decisions remain human-controlled

---

# Challenges Faced

* Resume parsing inconsistencies across PDF formats
* Semantic matching calibration
* Managing dependency compatibility
* Optimizing scoring transparency

---

# Future Improvements

* DOCX Resume Support
* Advanced Skill Extraction
* LinkedIn Profile Parsing
* LLM-Based Candidate Summaries
* ATS Compatibility Scoring
* Authentication System
* Database Integration
* PDF Report Generation
* Multi-Agent Architecture

---

# Sample Output

The application generates:

* Candidate rankings
* Weighted rubric scores
* Recommendation labels
* Downloadable shortlist CSV report
* Visual score comparison charts

---

# Learning Outcomes

Through this project, the following concepts were implemented:

* Natural Language Processing
* Semantic Search
* Resume Parsing
* Vector Embeddings
* Cosine Similarity
* Streamlit Dashboard Development
* AI-based Recommendation Systems
* Secure AI Application Design

---

# Author

Kshitisha Negi

Final Year AI/ML Student

---

# License

This project is developed for educational and internship evaluation purposes.
