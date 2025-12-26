import os
import re

# Common technical skills to look for in resumes
SKILLS_DB = [
    # Programming Languages
    'python', 'java', 'javascript', 'c++', 'c#', 'ruby', 'php', 'swift', 'kotlin', 'go',
    'rust', 'typescript', 'scala', 'perl', 'r', 'matlab', 'bash', 'shell', 'sql', 'html', 'css',
    # Frameworks & Libraries
    'django', 'flask', 'fastapi', 'react', 'angular', 'vue', 'node.js', 'express', 'spring',
    'laravel', 'rails', 'asp.net', '.net', 'jquery', 'bootstrap', 'tailwind', 'tensorflow',
    'pytorch', 'keras', 'scikit-learn', 'pandas', 'numpy', 'opencv',
    # Databases
    'mysql', 'postgresql', 'mongodb', 'sqlite', 'redis', 'oracle', 'sql server', 'firebase',
    'dynamodb', 'cassandra', 'elasticsearch',
    # Cloud & DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab',
    'ci/cd', 'terraform', 'ansible', 'linux', 'nginx', 'apache',
    # Tools & Technologies
    'rest api', 'graphql', 'microservices', 'agile', 'scrum', 'jira', 'confluence',
    'machine learning', 'deep learning', 'data science', 'artificial intelligence', 'nlp',
    'computer vision', 'blockchain', 'iot', 'cybersecurity',
    # Soft Skills
    'communication', 'leadership', 'teamwork', 'problem solving', 'analytical',
    'project management', 'time management', 'critical thinking',
]

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF file using pdfminer."""
    try:
        from pdfminer.high_level import extract_text
        return extract_text(pdf_path)
    except Exception as e:
        print(f"PDF extraction error: {e}")
        return ""

def extract_text_from_docx(docx_path):
    """Extract text from DOCX file."""
    try:
        import docx
        doc = docx.Document(docx_path)
        return "\n".join([para.text for para in doc.paragraphs])
    except ImportError:
        # Try alternate method
        try:
            import zipfile
            import xml.etree.ElementTree as ET
            with zipfile.ZipFile(docx_path, 'r') as z:
                xml_content = z.read('word/document.xml')
                tree = ET.fromstring(xml_content)
                texts = []
                for elem in tree.iter():
                    if elem.text:
                        texts.append(elem.text)
                return " ".join(texts)
        except Exception as e:
            print(f"DOCX extraction error: {e}")
            return ""
    except Exception as e:
        print(f"DOCX extraction error: {e}")
        return ""

def extract_skills_from_resume(resume_path):
    """
    Extracts skills from a resume file using keyword matching.
    Works with PDF and DOCX files.
    
    Returns: tuple (skills_string, skill_count, error_message)
    """
    if not os.path.exists(resume_path):
        return "", 0, "Resume file not found"
    
    # Extract text based on file type
    file_ext = os.path.splitext(resume_path)[1].lower()
    
    if file_ext == '.pdf':
        text = extract_text_from_pdf(resume_path)
    elif file_ext in ['.docx', '.doc']:
        text = extract_text_from_docx(resume_path)
    else:
        return "", 0, f"Unsupported file format: {file_ext}"
    
    if not text or len(text.strip()) < 50:
        return "", 0, "Could not extract text from resume. The file may be empty or image-based."
    
    # Convert to lowercase for matching
    text_lower = text.lower()
    
    # Find skills that appear in the resume
    found_skills = []
    for skill in SKILLS_DB:
        # Use word boundary matching to avoid partial matches
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    
    if found_skills:
        # Remove duplicates and sort
        found_skills = sorted(list(set(found_skills)))
        skill_count = len(found_skills)
        skills_str = ", ".join(found_skills)
        return skills_str, skill_count, None
    
    return "", 0, "No skills found. Try adding common keywords like Python, JavaScript, SQL, etc."


def extract_experience_from_resume(resume_path):
    """
    Extracts experience information from resume text.
    Looks for patterns like "X years experience" or experience sections.
    
    Returns: string with extracted experience or empty string
    """
    if not os.path.exists(resume_path):
        return ""
    
    file_ext = os.path.splitext(resume_path)[1].lower()
    if file_ext == '.pdf':
        text = extract_text_from_pdf(resume_path)
    elif file_ext in ['.docx', '.doc']:
        text = extract_text_from_docx(resume_path)
    else:
        return ""
    
    if not text:
        return ""
    
    # Common experience patterns
    patterns = [
        r'(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s+)?experience',
        r'experience\s*[:]\s*(\d+)\+?\s*(?:years?|yrs?)',
        r'(\d+)\+?\s*(?:years?|yrs?)\s+in\s+\w+',
    ]
    
    text_lower = text.lower()
    for pattern in patterns:
        match = re.search(pattern, text_lower)
        if match:
            years = match.group(1)
            return f"{years} years"
    
    return ""


def extract_qualification_from_resume(resume_path):
    """
    Extracts qualification/education from resume.
    Looks for degree names like B.Tech, MBA, etc.
    
    Returns: string with extracted qualification or empty string
    """
    if not os.path.exists(resume_path):
        return ""
    
    file_ext = os.path.splitext(resume_path)[1].lower()
    if file_ext == '.pdf':
        text = extract_text_from_pdf(resume_path)
    elif file_ext in ['.docx', '.doc']:
        text = extract_text_from_docx(resume_path)
    else:
        return ""
    
    if not text:
        return ""
    
    # Common degree/qualification keywords
    qualifications = [
        'ph.d', 'phd', 'doctorate',
        'm.tech', 'mtech', 'm.s.', 'ms', 'msc', 'm.sc', 'master',
        'mba', 'm.b.a',
        'b.tech', 'btech', 'b.e.', 'be', 'b.s.', 'bs', 'bsc', 'b.sc', 'bachelor',
        'bca', 'mca', 'b.com', 'bcom', 'm.com', 'mcom',
        'diploma', 'certification', 'certified',
    ]
    
    text_lower = text.lower()
    found_quals = []
    for qual in qualifications:
        pattern = r'\b' + re.escape(qual) + r'\b'
        if re.search(pattern, text_lower):
            found_quals.append(qual.upper())
    
    if found_quals:
        # Return the most likely primary qualification
        return found_quals[0]
    
    return ""


def extract_email_from_resume(resume_path):
    """
    Extracts email address from resume.
    
    Returns: string with extracted email or empty string
    """
    if not os.path.exists(resume_path):
        return ""
    
    file_ext = os.path.splitext(resume_path)[1].lower()
    if file_ext == '.pdf':
        text = extract_text_from_pdf(resume_path)
    elif file_ext in ['.docx', '.doc']:
        text = extract_text_from_docx(resume_path)
    else:
        return ""
    
    if not text:
        return ""
    
    # Email regex pattern
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(email_pattern, text)
    if match:
        return match.group(0).lower()
    
    return ""


def extract_phone_from_resume(resume_path):
    """
    Extracts phone number from resume.
    
    Returns: string with extracted phone or empty string
    """
    if not os.path.exists(resume_path):
        return ""
    
    file_ext = os.path.splitext(resume_path)[1].lower()
    if file_ext == '.pdf':
        text = extract_text_from_pdf(resume_path)
    elif file_ext in ['.docx', '.doc']:
        text = extract_text_from_docx(resume_path)
    else:
        return ""
    
    if not text:
        return ""
    
    # Phone number patterns (Indian and international)
    phone_patterns = [
        r'\+?91[\s-]?\d{10}',  # Indian with +91
        r'\d{10}',  # 10 digit number
        r'\+?1?[\s-]?\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{4}',  # US format
        r'\d{3}[\s-]?\d{3}[\s-]?\d{4}',  # XXX-XXX-XXXX
    ]
    
    for pattern in phone_patterns:
        match = re.search(pattern, text)
        if match:
            # Clean up the phone number
            phone = re.sub(r'[\s\-\(\)]', '', match.group(0))
            return phone
    
    return ""


def extract_name_from_resume(resume_path):
    """
    Extracts name from resume (usually the first prominent text).
    
    Returns: string with extracted name or empty string
    """
    if not os.path.exists(resume_path):
        return ""
    
    file_ext = os.path.splitext(resume_path)[1].lower()
    if file_ext == '.pdf':
        text = extract_text_from_pdf(resume_path)
    elif file_ext in ['.docx', '.doc']:
        text = extract_text_from_docx(resume_path)
    else:
        return ""
    
    if not text:
        return ""
    
    # Get the first few lines of text
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    
    # The name is usually in the first 3 lines, and is typically 2-4 words
    # Exclude lines that look like addresses, emails, or phone numbers
    email_pattern = r'@'
    phone_pattern = r'\d{10}'
    
    for line in lines[:5]:
        # Skip if contains email or phone
        if re.search(email_pattern, line) or re.search(phone_pattern, line):
            continue
        # Skip if too long (probably not a name)
        if len(line) > 50:
            continue
        # Skip if contains common non-name words
        skip_words = ['resume', 'cv', 'curriculum', 'objective', 'summary', 'profile', 'address']
        if any(word in line.lower() for word in skip_words):
            continue
        # Check if it looks like a name (2-4 capitalized words)
        words = line.split()
        if 1 <= len(words) <= 5:
            # Check if words start with capital letters
            if all(word[0].isupper() for word in words if word and word[0].isalpha()):
                return line
    
    return ""