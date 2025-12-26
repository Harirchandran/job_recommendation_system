from django.urls import path
from . import views

urlpatterns = [
    path('register/candidate/', views.register_candidate, name='register_candidate'),
    path('register/company/', views.register_company, name='register_company'),
    
    path('candidate/dashboard/', views.candidate_dashboard, name='candidate_dashboard'),
    path('candidate/profile/', views.update_profile, name='update_profile'),
    path('candidate/resume/', views.manage_resume, name='manage_resume'),
    path('candidate/my-applications/', views.my_applications, name='my_applications'),
    path('candidate/toggle-public/', views.toggle_public, name='toggle_public'),  # DEPRECATED - kept for URL reverse compatibility
    path('candidate/feedback/', views.submit_feedback, name='submit_feedback'),
    path('candidate/jobs/', views.recommended_jobs, name='recommended_jobs'),
    path('apply/<int:job_id>/', views.apply_job, name='apply_job'),
    
    path('company/dashboard/', views.company_dashboard, name='company_dashboard'),
    path('company/post-job/', views.post_job, name='post_job'),
    path('company/job/edit/<int:job_id>/', views.edit_job, name='edit_job'),
    path('company/job/delete/<int:job_id>/', views.delete_job, name='delete_job'),
    path('company/applicants/<int:job_id>/', views.view_applicants, name='view_applicants'),
    path('company/application/status/<int:aid>/<str:status>/', views.update_application_status, name='update_application_status'),
    path('company/shortlisted/', views.shortlisted_candidates, name='shortlisted_candidates'),
    path('dashboard/', views.smart_redirect, name='smart_redirect'),
]