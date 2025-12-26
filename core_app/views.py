from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.views.decorators.cache import never_cache
from .models import CustomUser, Candidate, Company, Job, Application
from .forms import CandidateRegisterForm, CompanyRegisterForm, JobPostForm, CandidateProfileForm, ResumeUploadForm # Added new forms
from .utils.resume_parser import extract_skills_from_resume
from .utils.job_matcher import calculate_match_score
from .utils.personality_test import calculate_big_five

from django.contrib.auth import logout
from django.contrib import messages

def index(request):
    """
    Renders the homepage.
    """
    return render(request, 'index.html')

def login_view(request):
    from django.contrib.auth.forms import AuthenticationForm
    from django.contrib import messages

    if request.user.is_authenticated:
        return redirect('smart_redirect')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                # Company Approval Check
                if user.utype == 'company' and not user.is_approved:
                    logout(request)
                    messages.error(request, 'Your company account is pending approval.')
                    return redirect('login')
                
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                
                # Smart Redirect
                if user.is_superuser or user.is_staff:
                     return redirect('/admin/')
                elif user.utype == 'company':
                    return redirect('company_dashboard')
                elif user.utype == 'admin': # Kept for explicit admin role
                    return redirect('/admin/')
                else:
                    return redirect('candidate_dashboard')
            else:
                 messages.error(request, 'Invalid username or password.')
        else:
             messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    """
    Logs out the user and redirects to the homepage.
    """
    logout(request)
    return redirect('index')

# Also add the Post Job view for companies
@never_cache
@login_required
def post_job(request):
    """
    Allows a company user to post a new job vacancy.
    """
    if request.user.utype != 'company' or not hasattr(request.user, 'company_profile'):
        messages.error(request, 'Access denied. Company account required.')
        return redirect('index')
    
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.company = request.user.company_profile
            job.save()
            messages.success(request, 'Job posted successfully!')
            return redirect('company_dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = JobPostForm()
    return render(request, 'company/post_job.html', {'form': form})

@never_cache
@login_required
def edit_job(request, job_id):
    if request.user.utype != 'company':
        messages.error(request, 'Access denied.')
        return redirect('index')
    job = get_object_or_404(Job, jid=job_id, company__user=request.user)
    if request.method == 'POST':
        form = JobPostForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('company_dashboard')
    else:
        form = JobPostForm(instance=job)
    return render(request, 'company/edit_job.html', {'form': form})

@login_required
@require_POST
def delete_job(request, job_id):
    if request.user.utype != 'company':
        messages.error(request, 'Access denied.')
        return redirect('index')
    job = get_object_or_404(Job, jid=job_id, company__user=request.user)
    job.delete()
    messages.success(request, 'Job deleted successfully!')
    return redirect('company_dashboard')
# --- AUTHENTICATION ---
def register_candidate(request):
    """
    Registers a new candidate user.
    Handles file upload for resume and automatically triggers resume parsing.
    """
    if request.user.is_authenticated:
        return redirect('smart_redirect')

    if request.method == 'POST':
        form = CandidateRegisterForm(request.POST)
        if form.is_valid():
            # Create User
            user = CustomUser.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
                utype='candidate'
            )
            # Create Candidate Profile with empty fields (will be filled from CV)
            Candidate.objects.create(
                user=user,
                name='',  # Will be extracted from CV
                email=''  # Will be extracted from CV
            )
            
            login(request, user)
            messages.success(request, 'Account created! Please upload your CV to continue.')
            return redirect('candidate_dashboard')
    else:
        form = CandidateRegisterForm()
    return render(request, 'accounts/register_candidate.html', {'form': form})

def register_company(request):
    """
    Registers a new company user.
    Sets is_approved to False initially, requiring admin approval.
    """
    if request.user.is_authenticated:
        return redirect('smart_redirect')

    if request.method == 'POST':
        form = CompanyRegisterForm(request.POST)
        if form.is_valid():
            # Username validation is now handled in the form's clean_username method

            user = CustomUser.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password'],
                utype='company',
                is_approved=False # Admin must approve
            )
            company = form.save(commit=False)
            company.user = user
            company.save()
            return render(request, 'accounts/register_success.html') # Show success message
    else:
        form = CompanyRegisterForm()
    return render(request, 'accounts/register_company.html', {'form': form})

# --- CANDIDATE VIEWS ---
@never_cache
@login_required
def candidate_dashboard(request):
    """
    Displays the candidate dashboard.
    Shows jobs recommended based on the skill match score (> 10%).
    """
    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')
    
    if not hasattr(request.user, 'candidate_profile'):
        messages.error(request, "Candidate profile not found.")
        return redirect('index')

    # Recommend jobs based on Match Score
    candidate = request.user.candidate_profile
    jobs = Job.objects.all()
    
    recommended_jobs = []
    for job in jobs:
        score = calculate_match_score(candidate.extracted_skills, job.description)
        if score > 10: # Only show relevant jobs
            recommended_jobs.append({'job': job, 'score': score})
    
    # Sort by highest score
    recommended_jobs.sort(key=lambda x: x['score'], reverse=True)
    
    return render(request, 'candidate/dashboard.html', {'jobs': recommended_jobs})

@never_cache
@login_required
def recommended_jobs(request):
    """
    Displays all recommended jobs for the candidate.
    Validates session to ensure correct user access.
    """
    # Session validation - ensure user is logged in and is a candidate
    if not request.user.is_authenticated:
        messages.error(request, "Please log in to view job recommendations.")
        return redirect('login')
    
    if request.user.utype != 'candidate':
        messages.error(request, "Access denied. Candidate account required.")
        return redirect('index')
    
    if not hasattr(request.user, 'candidate_profile'):
        messages.error(request, "Candidate profile not found.")
        return redirect('index')
    
    candidate = request.user.candidate_profile
    
    # Require resume to view recommendations
    if not candidate.resume:
        messages.warning(request, "Please upload your CV first to see job recommendations.")
        return redirect('candidate_dashboard')
    
    # Get all jobs and calculate match scores
    jobs = Job.objects.all()
    recommended_jobs = []
    
    for job in jobs:
        score = calculate_match_score(candidate.extracted_skills or '', job.description)
        recommended_jobs.append({'job': job, 'score': score})
    
    # Sort by highest score
    recommended_jobs.sort(key=lambda x: x['score'], reverse=True)
    
    return render(request, 'candidate/recommended_jobs.html', {'jobs': recommended_jobs, 'candidate': candidate})

@never_cache
@login_required
def update_profile(request):
    """
    View to edit candidate profile details (Bio-data/Skills).
    """
    if not hasattr(request.user, 'candidate_profile'):
        messages.error(request, 'Candidate profile not found.')
        return redirect('index')
    candidate = request.user.candidate_profile
    if request.method == 'POST':
        form = CandidateProfileForm(request.POST, instance=candidate)
        if form.is_valid():
            form.save()
            return redirect('candidate_dashboard')
    else:
        form = CandidateProfileForm(instance=candidate)
    return render(request, 'candidate/update_profile.html', {'form': form})

@never_cache
@login_required
def manage_resume(request):
    """
    View to upload or delete resume.
    Triggers parsing on upload.
    """
    if not hasattr(request.user, 'candidate_profile'):
        messages.error(request, 'Candidate profile not found.')
        return redirect('index')
    candidate = request.user.candidate_profile
    if request.method == 'POST':
        if 'delete' in request.POST:
            # Delete logic
            candidate.resume.delete()
            candidate.extracted_skills = ""
            candidate.save()
            messages.success(request, "Resume deleted successfully.")
            return redirect('manage_resume')
        else:
            # Upload logic
            form = ResumeUploadForm(request.POST, request.FILES, instance=candidate)
            if form.is_valid():
                candidate = form.save()
                # Auto Parse - Extract ALL fields from CV
                try:
                    if candidate.resume:
                        from .utils.resume_parser import (
                            extract_experience_from_resume, 
                            extract_qualification_from_resume,
                            extract_email_from_resume,
                            extract_phone_from_resume,
                            extract_name_from_resume
                        )
                        
                        resume_path = candidate.resume.path
                        
                        # Extract skills
                        skills, skill_count, error = extract_skills_from_resume(resume_path)
                        candidate.extracted_skills = skills
                        
                        # Extract name (if empty)
                        if not candidate.name:
                            name = extract_name_from_resume(resume_path)
                            if name:
                                candidate.name = name
                        
                        # Extract email (if empty)
                        if not candidate.email:
                            email = extract_email_from_resume(resume_path)
                            if email:
                                candidate.email = email
                        
                        # Extract phone (if empty)
                        if not candidate.phone:
                            phone = extract_phone_from_resume(resume_path)
                            if phone:
                                candidate.phone = phone
                        
                        # Extract experience (if empty)
                        if not candidate.experience:
                            exp = extract_experience_from_resume(resume_path)
                            if exp:
                                candidate.experience = exp
                        
                        # Extract qualification (if empty)
                        if not candidate.qualification:
                            qual = extract_qualification_from_resume(resume_path)
                            if qual:
                                candidate.qualification = qual
                        
                        candidate.save()
                        
                        messages.success(request, f"Resume uploaded! Extracted profile information and {skill_count} skills.")
                except Exception as e:
                    print(f"Resume parse error: {e}")
                    messages.warning(request, f"Resume uploaded but some parsing failed: {str(e)}")
                return redirect('candidate_dashboard')
    else:
        form = ResumeUploadForm(instance=candidate)
    
    # Calculate skill count for template display
    skill_count = 0
    if candidate.extracted_skills:
        skill_count = len([s.strip() for s in candidate.extracted_skills.split(',') if s.strip()])
    
    return render(request, 'candidate/manage_resume.html', {'form': form, 'candidate': candidate, 'skill_count': skill_count})

@login_required
def toggle_public(request):
    """
    DEPRECATED: Visibility feature removed.
    This view is kept for URL reverse compatibility but does nothing.
    """
    return redirect('candidate_dashboard')

@never_cache
@login_required
def my_applications(request):
    """
    Displays a list of jobs the candidate has applied to.
    """
    if request.user.utype != 'candidate':
        return redirect('index')
    
    applications = Application.objects.filter(candidate__user=request.user).order_by('-applied_at')
    return render(request, 'candidate/my_applications.html', {'applications': applications})

@never_cache
@login_required
def apply_job(request, job_id):
    """
    Handles job application.
    Calculates Big Five personality scores from the quiz and saves the application with match % and personality score.
    """
    job = get_object_or_404(Job, pk=job_id)
    candidate = request.user.candidate_profile
    
    # Edge Case: Check if user already applied
    if Application.objects.filter(job=job, candidate=candidate).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('candidate_dashboard')

    if request.method == 'POST':
        # Get Personality Quiz Answers
        try:
            answers = {
                'q1': request.POST.get('q1', '0'), 'q2': request.POST.get('q2', '0'),
                'q3': request.POST.get('q3', '0'), 'q4': request.POST.get('q4', '0'),
                'q5': request.POST.get('q5', '0'), 'q6': request.POST.get('q6', '0'),
                'q7': request.POST.get('q7', '0'), 'q8': request.POST.get('q8', '0'),
                'q9': request.POST.get('q9', '0'), 'q10': request.POST.get('q10', '0'),
            }
            personality_scores = calculate_big_five(answers)
            # Handle case where extracted_skills might be None
            skills = candidate.extracted_skills if candidate.extracted_skills else ""
            match_score = calculate_match_score(skills, job.description)
            
            Application.objects.create(
                job=job,
                candidate=candidate,
                personality_score=personality_scores,
                match_percentage=match_score
            )
            messages.success(request, f'Application submitted! Match Score: {match_score}%')
            return redirect('candidate_dashboard')
        except Exception as e:
            # Handle unexpected errors
            print(f"Error applying to job: {e}")
            messages.error(request, 'An error occurred while submitting your application. Please try again.')
            return redirect('candidate_dashboard')
        
    return render(request, 'candidate/personality_quiz.html', {'job': job})

# --- COMPANY VIEWS ---
@never_cache
@login_required
def company_dashboard(request):
    """
    Displays the company dashboard with a list of posted jobs.
    """
    if request.user.utype != 'company' or not hasattr(request.user, 'company_profile'):
        messages.error(request, 'Access denied. Company account required.')
        return redirect('index')
    
    company = request.user.company_profile
    jobs = Job.objects.filter(company=company)
    return render(request, 'company/dashboard.html', {'jobs': jobs})

@never_cache
@login_required
def view_applicants(request, job_id):
    """
    View applicants for a specific job, ordered by match percentage.
    """
    if request.user.utype != 'company':
        messages.error(request, 'Access denied.')
        return redirect('index')
    
    # Ensure the job belongs to this company
    job = get_object_or_404(Job, pk=job_id, company__user=request.user)
    applications = Application.objects.filter(job=job).order_by('-match_percentage')
    return render(request, 'company/applicant_analysis.html', {'job': job, 'applications': applications})

@never_cache
@login_required
def update_application_status(request, aid, status):
    """
    Updates the status of an application (Shortlisted/Rejected).
    """
    if request.user.utype != 'company':
        return redirect('index')
    
    application = get_object_or_404(Application, aid=aid, job__company__user=request.user)
    
    if status in ['Shortlisted', 'Rejected', 'Pending']:
        application.status = status
        application.save()
        messages.success(request, f"Candidate marked as {status}.")
    
    return redirect('view_applicants', job_id=application.job.jid)

@never_cache
@login_required
def shortlisted_candidates(request):
    """
    Displays all candidates shortlisted by the company.
    """
    if request.user.utype != 'company':
        return redirect('index')
    
    # Filter applications where status is 'Shortlisted' for jobs posted by this company
    shortlisted_apps = Application.objects.filter(
        job__company__user=request.user, 
        status='Shortlisted'
    ).select_related('candidate', 'job')
    
    return render(request, 'company/shortlisted_candidates.html', {'applications': shortlisted_apps})
# --- ADD THIS TO THE BOTTOM OF core_app/views.py ---

@never_cache
@login_required
def smart_redirect(request):
    """
    Checks the user type and redirects them to the correct dashboard.
    """
    if request.user.is_superuser or request.user.is_staff:
        return redirect('/admin/')
    
    if request.user.utype == 'company':
        return redirect('company_dashboard')
    elif request.user.utype == 'candidate':
        return redirect('candidate_dashboard')
    elif request.user.utype == 'admin':
        return redirect('/admin/')
    else:
        return redirect('index')

# --- FEEDBACK SYSTEM ---
@never_cache
@login_required
def submit_feedback(request):
    """
    Allows candidates to submit feedback that admin can view.
    """
    if request.user.utype != 'candidate' or not hasattr(request.user, 'candidate_profile'):
        messages.error(request, 'Access denied. Candidate account required.')
        return redirect('index')
    
    from .forms import FeedbackForm
    from .models import Feedback
    
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            Feedback.objects.create(
                candidate=request.user.candidate_profile,
                subject=form.cleaned_data['subject'],
                message=form.cleaned_data['message']
            )
            messages.success(request, 'Thank you! Your feedback has been submitted.')
            return redirect('candidate_dashboard')
    else:
        form = FeedbackForm()
    
    return render(request, 'candidate/submit_feedback.html', {'form': form})