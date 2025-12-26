# Job Recommendation System

A Django-based web application that connects companies and candidates using intelligent resume parsing and personality analysis.

## Features

- **Candidate Portal**: Upload resumes, view matched jobs, and apply with a personality test.
- **Company Portal**: Post jobs and view matched applicants with calculated compatibility scores.
- **Resume Parsing**: Automatically pulls skills from PDF resumes (using `pyresparser`).
- **Smart Matching**: Recommends jobs based on Cosine Similarity between resume skills and job descriptions.
- **Personality Analysis**: "Big Five" personality trait assessment for applicants.

## Prerequisites

- Python 3.8+
- pip

## Setup Instructions

1.  **Clone the repository** (if applicable) or navigate to the project folder.

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    python -m spacy download en_core_web_sm
    ```
    *Note: You may need to install nltk data if prompted.*

4.  **Run Migrations**:
    ```bash
    python manage.py migrate
    ```

5.  **Create Superuser (Admin)**:
    ```bash
    python manage.py createsuperuser
    ```

6.  **Run the Server**:
    ```bash
    python manage.py runserver
    ```

## Usage

- **Admin**: Go to `/admin` to approve Company registrations.
- **Company**: Register at `/register/company`. Once approved, login to post jobs.
- **Candidate**: Register at `/register/candidate`. Upload your resume to get job recommendations.

## Project Structure

- `core_app/`: Main application logic (Models, Views, Utils).
- `media/`: Stores uploaded resumes.
- `templates/`: HTML templates.
- `Job_Portal_Config/`: Project settings.

