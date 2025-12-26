# Job Recommendation System - Setup Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

---

## Quick Start (Fresh Install)

### Step 1: Navigate to Project Folder
```bash
cd Job_Recommendation_Project
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Delete Old Database (Fresh Start)
```bash
# Delete existing database
del db.sqlite3

# Delete old migrations (keep __init__.py)
del core_app\migrations\0*.py
```

### Step 5: Create Fresh Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Admin User
```bash
python manage.py createsuperuser
```
Enter:
- Username: `admin`
- Email: (press Enter to skip)
- Password: `admin123` (or your choice)

### Step 7: Run the Server
```bash
python manage.py runserver
```

### Step 8: Access the Application
- **Homepage:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/
- **Candidate Register:** http://127.0.0.1:8000/register/candidate/
- **Company Register:** http://127.0.0.1:8000/register/company/

---

## Default Login Credentials

| User Type | Username | Password | Notes |
|-----------|----------|----------|-------|
| Admin | admin | admin123 | Create via `createsuperuser` |
| Company | (register) | - | Requires admin approval |
| Candidate | (register) | - | Immediate access |

---

## Required Dependencies

```
Django>=4.0
pdfminer.six
python-docx
```

If `requirements.txt` is missing, create it:
```bash
pip install Django pdfminer.six python-docx
pip freeze > requirements.txt
```

---

## Folder Structure

```
Job_Recommendation_Project/
├── core_app/
│   ├── migrations/
│   ├── templates/
│   ├── utils/
│   │   ├── resume_parser.py
│   │   ├── job_matcher.py
│   │   └── personality_test.py
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── media/
│   └── resumes/         (uploaded CVs)
├── static/
│   └── css/
├── templates/
│   ├── accounts/
│   ├── candidate/
│   └── company/
├── db.sqlite3           (database)
├── manage.py
└── requirements.txt
```

---

## Troubleshooting

### "No module named 'pdfminer'"
```bash
pip install pdfminer.six
```

### "No module named 'docx'"
```bash
pip install python-docx
```

### Migration Errors
```bash
# Reset migrations
del core_app\migrations\0*.py
del db.sqlite3
python manage.py makemigrations core_app
python manage.py migrate
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

---

## Testing the Application

### 1. Register as Candidate
- Go to `/register/candidate/`
- Enter username and password
- You'll see "Upload CV" prompt

### 2. Upload Resume
- Upload a PDF with skills listed
- Profile will auto-fill

### 3. Register as Company
- Go to `/register/company/`
- Fill company details
- Wait for admin approval

### 4. Approve Company (Admin)
- Login to `/admin/`
- Go to Companies
- Select company → Approve

### 5. Post Job (Company)
- Login as company
- Post a job with skills in description

### 6. View Recommendations (Candidate)
- Click "Search Jobs"
- See jobs matched to your skills
