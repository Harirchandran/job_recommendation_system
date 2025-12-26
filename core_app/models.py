from django.db import models
from django.contrib.auth.models import AbstractUser

# 1. LOGIN / USER TABLE 
# We extend Django's default auth system to handle 'uid', 'uname', 'upass', 'utype'
class CustomUser(AbstractUser):
    """
    Custom user model extending AbstractUser.
    Includes user type (Admin, Company, Candidate) and approval status.
    """
    USER_TYPE_CHOICES = (
        ('admin', 'Admin'),
        ('company', 'Company'),
        ('candidate', 'Candidate'),
    )
    # 'uid' is handled automatically by Django as 'id'
    # 'uname' is handled as 'username'
    # 'upass' is handled as 'password'
    utype = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='candidate')
    
    # Status to approve companies [cite: 33]
    is_approved = models.BooleanField(default=False) 

# 2. COMPANY TABLE [cite: 52]
class Company(models.Model):
    """
    Model representing a Company profile.
    Linked to a CustomUser with utype='company'.
    """
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='company_profile')
    cmid = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=200)  # 'Adr' in doc
    location = models.CharField(max_length=100) # 'Loc' in doc
    email = models.EmailField()
    website = models.URLField(blank=True)       # 'Web' in doc
    phone = models.CharField(max_length=15)     # 'Phno' in doc

    def __str__(self):
        return self.name

# 3. CANDIDATE TABLE
class Candidate(models.Model):
    """
    Model representing a Candidate profile.
    Linked to a CustomUser with utype='candidate'.
    Stores resume and extracted skills.
    """
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, related_name='candidate_profile')
    cnid = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)     # 'Cname' in doc
    
    # Optional fields during registration
    address = models.CharField(max_length=200, blank=True, null=True)
    qualification = models.CharField(max_length=100, blank=True, null=True) # 'Qual' in doc
    email = models.EmailField()
    experience = models.CharField(max_length=100, blank=True, null=True) # 'Exp' in doc
    phone = models.CharField(max_length=15, blank=True, null=True)
    
    # Resume File Upload (Essential for Parser)
    # Made nullable as it's not required at registration
    resume = models.FileField(upload_to='resumes/', blank=True, null=True) 
    
    # Store Extracted Skills (For Matching Algorithm)
    extracted_skills = models.TextField(blank=True, null=True) 
    
    # Visibility Flag
    is_public = models.BooleanField(default=False) # Only public profiles can view recommended jobs 

    def __str__(self):
        return self.name

# 4. JOB / VACANCY TABLE [cite: 56]
class Job(models.Model):
    """
    Model representing a Job Vacancy posted by a Company.
    """
    jid = models.AutoField(primary_key=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE) # Link job to company
    title = models.CharField(max_length=100)       # 'jbname' in doc
    description = models.TextField()               # 'Jbdec' in doc
    last_date = models.DateField()                 # 'Lds' in doc
    salary = models.CharField(max_length=50)
    experience_req = models.CharField(max_length=50) # 'Edc' in doc

    def __str__(self):
        return self.title

# 5. APPLICATION & ANALYSIS TABLE [cite: 58]
# This stores the "Big Five" scores and the "Match Percentage"
class Application(models.Model):
    """
    Model representing a Job Application.
    Stores the Big Five personality score and the Resume Match Percentage.
    """
    aid = models.AutoField(primary_key=True)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)      # 'Jid' in doc
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE) # 'Uid' in doc
    
    applied_at = models.DateTimeField(auto_now_add=True)
    
    # Personality Scores (Openness, Extraversion, Agreeableness, Neuroticism, Conscientiousness) [cite: 14]
    personality_score = models.JSONField(default=dict) # Stores {"openness": 5, "extraversion": 7...}
    
    # Resume Match Score (Calculated by CV Analysis)
    match_percentage = models.FloatField(default=0.0)

    # Status (Pending/Shortlisted/Rejected)
    status = models.CharField(max_length=20, default='Pending')

    def __str__(self):
        return f"{self.candidate.name} applied for {self.job.title}"

# 6. FEEDBACK TABLE
class Feedback(models.Model):
    """
    Model representing feedback submitted by candidates.
    Admin can view all feedbacks.
    """
    fid = models.AutoField(primary_key=True)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"Feedback from {self.candidate.name}: {self.subject[:30]}"