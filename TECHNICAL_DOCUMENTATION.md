# Job Recommendation System - Technical Documentation

## 1. Data Flow Diagrams (DFD)

### Level 0 - Context Diagram
```mermaid
flowchart LR
    C[Candidate] -->|Register/Login| S((Job Recommendation System))
    C -->|Upload CV| S
    C -->|Apply for Jobs| S
    S -->|Job Recommendations| C
    S -->|Application Status| C
    
    CO[Company] -->|Register/Login| S
    CO -->|Post Jobs| S
    CO -->|View Applicants| S
    S -->|Candidate Profiles| CO
    
    A[Admin] -->|Approve Companies| S
    A -->|View Feedbacks| S
    S -->|System Reports| A
```

### Level 1 - Main Processes
```mermaid
flowchart TB
    subgraph "1.0 User Management"
        R1[1.1 Registration]
        R2[1.2 Authentication]
        R3[1.3 Profile Management]
    end
    
    subgraph "2.0 CV Processing"
        C1[2.1 CV Upload]
        C2[2.2 Text Extraction]
        C3[2.3 Skill Parsing]
        C4[2.4 Profile Auto-fill]
    end
    
    subgraph "3.0 Job Management"
        J1[3.1 Post Job]
        J2[3.2 Edit/Delete Job]
        J3[3.3 View Applications]
    end
    
    subgraph "4.0 Job Matching"
        M1[4.1 Skill Matching]
        M2[4.2 Score Calculation]
        M3[4.3 Recommendations]
    end
    
    subgraph "5.0 Application Process"
        A1[5.1 Personality Quiz]
        A2[5.2 Submit Application]
        A3[5.3 Status Update]
    end
    
    C1 --> C2 --> C3 --> C4
    J1 --> M1
    C3 --> M1 --> M2 --> M3
    M3 --> A1 --> A2 --> A3
```

---

## 2. Database Table Design

### 2.1 CustomUser (Login Table)
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| id | AutoField | PK | User ID |
| username | VARCHAR(150) | UNIQUE, NOT NULL | Login username |
| password | VARCHAR(128) | NOT NULL | Hashed password |
| email | VARCHAR(254) | NULL | Email address |
| utype | VARCHAR(10) | NOT NULL | User type: admin/company/candidate |
| is_approved | BOOLEAN | DEFAULT FALSE | Company approval status |
| is_staff | BOOLEAN | DEFAULT FALSE | Admin access |

### 2.2 Company
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| cmid | AutoField | PK | Company ID |
| user_id | INTEGER | FK → CustomUser | Link to user account |
| name | VARCHAR(100) | NOT NULL | Company name |
| address | VARCHAR(200) | NOT NULL | Company address |
| location | VARCHAR(100) | NOT NULL | City/Location |
| email | VARCHAR(254) | NOT NULL | Contact email |
| website | VARCHAR(200) | NULL | Company website |
| phone | VARCHAR(15) | NOT NULL | Contact phone |

### 2.3 Candidate
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| cnid | AutoField | PK | Candidate ID |
| user_id | INTEGER | FK → CustomUser | Link to user account |
| name | VARCHAR(100) | NULL | Full name (from CV) |
| email | VARCHAR(254) | NULL | Email (from CV) |
| phone | VARCHAR(15) | NULL | Phone (from CV) |
| address | VARCHAR(200) | NULL | Address |
| qualification | VARCHAR(100) | NULL | Highest qualification |
| experience | VARCHAR(100) | NULL | Years of experience |
| resume | FileField | NULL | Uploaded CV file |
| extracted_skills | TEXT | NULL | Parsed skills from CV |
| is_public | BOOLEAN | DEFAULT FALSE | Profile visibility (deprecated) |

### 2.4 Job
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| jid | AutoField | PK | Job ID |
| company_id | INTEGER | FK → Company | Posted by company |
| title | VARCHAR(100) | NOT NULL | Job title |
| description | TEXT | NOT NULL | Job description |
| salary | VARCHAR(50) | NOT NULL | Salary range |
| experience_req | VARCHAR(50) | NOT NULL | Required experience |
| last_date | DATE | NOT NULL | Application deadline |

### 2.5 Application
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| aid | AutoField | PK | Application ID |
| job_id | INTEGER | FK → Job | Applied job |
| candidate_id | INTEGER | FK → Candidate | Applicant |
| applied_at | DATETIME | AUTO | Application timestamp |
| personality_score | JSON | DEFAULT {} | Big Five test results |
| match_percentage | FLOAT | DEFAULT 0.0 | CV match score |
| status | VARCHAR(20) | DEFAULT 'Pending' | Pending/Shortlisted/Rejected |

### 2.6 Feedback
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| fid | AutoField | PK | Feedback ID |
| candidate_id | INTEGER | FK → Candidate | Submitted by |
| subject | VARCHAR(200) | NOT NULL | Feedback subject |
| message | TEXT | NOT NULL | Feedback content |
| created_at | DATETIME | AUTO | Submission time |
| is_resolved | BOOLEAN | DEFAULT FALSE | Admin resolution status |

---

## 3. Complete Working Flow

### 3.1 Candidate Flow
```mermaid
flowchart TD
    A[Register: Username + Password] --> B[Login]
    B --> C{Has Resume?}
    C -->|No| D[Show Upload CV Prompt]
    D --> E[Upload CV PDF/DOCX]
    E --> F[Parse CV: Extract name, email, phone, skills, qualification, experience]
    F --> G[Auto-fill Profile]
    C -->|Yes| G
    G --> H[View Dashboard with Profile Summary]
    H --> I[Click 'Search Jobs']
    I --> J[View Recommended Jobs with Match %]
    J --> K[Apply for Job]
    K --> L[Take Personality Quiz - 10 Questions]
    L --> M[Submit Application]
    M --> N[Track Application Status]
```

### 3.2 Company Flow
```mermaid
flowchart TD
    A[Register with Company Details] --> B[Wait for Admin Approval]
    B --> C[Login after Approval]
    C --> D[Company Dashboard]
    D --> E[Post New Job]
    D --> F[View Posted Jobs]
    F --> G[View Applicants for Job]
    G --> H[Analyze Candidate: CV Match + Personality Scores]
    H --> I{Decision}
    I -->|Accept| J[Shortlist Candidate]
    I -->|Reject| K[Reject Candidate]
    D --> L[View All Shortlisted Candidates]
```

### 3.3 Admin Flow
```mermaid
flowchart TD
    A[Login to Django Admin] --> B[Admin Dashboard]
    B --> C[View Pending Companies]
    C --> D[Approve/Reject Company]
    B --> E[View All Candidates]
    B --> F[View All Jobs]
    B --> G[View Candidate Feedbacks]
    G --> H[Mark Feedback as Resolved]
```

---

## 4. Entity Relationship Diagram
```mermaid
erDiagram
    CUSTOMUSER ||--o| COMPANY : "has"
    CUSTOMUSER ||--o| CANDIDATE : "has"
    COMPANY ||--o{ JOB : "posts"
    CANDIDATE ||--o{ APPLICATION : "submits"
    CANDIDATE ||--o{ FEEDBACK : "gives"
    JOB ||--o{ APPLICATION : "receives"
    
    CUSTOMUSER {
        int id PK
        string username
        string password
        string utype
        boolean is_approved
    }
    
    COMPANY {
        int cmid PK
        int user_id FK
        string name
        string location
        string email
    }
    
    CANDIDATE {
        int cnid PK
        int user_id FK
        string name
        string email
        text extracted_skills
        file resume
    }
    
    JOB {
        int jid PK
        int company_id FK
        string title
        text description
        date last_date
    }
    
    APPLICATION {
        int aid PK
        int job_id FK
        int candidate_id FK
        float match_percentage
        json personality_score
        string status
    }
    
    FEEDBACK {
        int fid PK
        int candidate_id FK
        string subject
        text message
        boolean is_resolved
    }
```

---

## 5. System Modules Summary

| Module | Features |
|--------|----------|
| **Authentication** | Register, Login, Logout, Session Management |
| **Candidate** | CV Upload, Profile Management, Job Search, Apply, Track Applications, Submit Feedback |
| **Company** | Post Jobs, Edit/Delete Jobs, View Applicants, Analyze CV Match, Shortlist/Reject |
| **Admin** | Approve Companies, View All Data, Manage Feedbacks |
| **CV Parser** | Extract: Name, Email, Phone, Skills, Qualification, Experience |
| **Job Matcher** | Calculate skill match percentage between CV and job description |
| **Personality Test** | 10-question Big Five assessment during application |
