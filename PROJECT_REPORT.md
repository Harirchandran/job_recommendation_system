# Intelligent Job Recommendation System with Personality Analysis

## 1. Project Overview
This is an advanced **Web-Based Job Recommendation System** built with **Django**. Unlike traditional job portals that only match keywords (e.g., "Python developer"), this project uses a **Hybrid Matching Algorithm**. It combines:
1.  **Technical Fit**: Automatically extracts skills from the candidate's Resume (CV) using NLP.
2.  **Cultural/Personality Fit**: Evaluates the candidate using the "Big Five" (OCEAN) personality traits model.

## 2. Uniqueness & Innovation
What makes this project unique for a college final year project?

*   **resume Parsing (NLP)**: Instead of manual data entry, the system uses Natural Language Processing (NLTK) to read PDF/Word resumes and extract skills automatically.
*   **Psychometric Analysis**: It incorporates a psychological dimension (Personality Test) to predict if a candidate fits the company culture, not just the job description.
*   **Weighted Scoring**: The matching engine calculates a detailed "Match Percentage" based on overlapping skills and required personality traits.
*   **Modern UI (Glassmorphism)**: Typically, college projects have basic Bootstrap designs. This project uses a custom-written **Glassmorphism Design System** (translucent cards, gradients, blur effects) for a premium, futuristic look.

## 3. How It Works (Workflow)
### For Candidates:
1.  **Sign Up**: Register an account.
2.  **Profile & Resume**: Upload a resume. The system *instantly* scans it, extracts skills (e.g., "Python, SQL, Teamwork"), and adds them to the profile.
3.  **Personality Quiz**: Take a short quiz to determine Big Five traits: Openness, Conscientiousness, Extraversion, Agreeableness, Neuroticism.
4.  **Smart Recommendations**: The dashboard shows jobs sorted by compatibility (e.g., "95% Match"). 
5.  **Apply**: One-click application for suitable roles.

### For Companies:
1.  **Post Jobs**: Create job listings with required skills and preferred personality types.
2.  **Auto-Analysis**: When candidates apply, the system auto-grades them.
3.  **Shortlisting Dashboard**: View applicants ranked by score. See their skills and personality charts side-by-side. 
4.  **Action**: Shortlist or Reject candidates with status tracking.

## 4. Technical Stack
*   **Backend**: Python, Django Framework (MTV Architecture).
*   **Database**: SQLite (default) / PostgreSQL (production ready).
*   **AI/NLP**: `pyresparser`, `nltk` (for text mining resumes), `spacy`.
*   **Frontend**: HTML5, Vanilla CSS (Glassmorphism), JavaScript (Modals, AJAX).
*   **Security**: Django Auth, CSRF protection, `@never_cache` (anti-back-button), Role-based Access Control (RBAC).

## 5. Type of Project
This falls under:
*   **Web Development**: Full-stack implementation.
*   **Artificial Intelligence / NLP**: Skill extraction and text processing.
*   **Data Mining / Information Retrieval**: Intelligent search and ranking of candidates.

This is an ideal **Final Year Computer Science / IT Project** because it solves a real-world problem (hiring mismatch) using a combination of modern web technologies and AI concepts.
