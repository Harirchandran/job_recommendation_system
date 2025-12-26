from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Company, Candidate, Job, Application, Feedback

# 1. Custom User Admin
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'utype', 'is_approved', 'is_staff')
    list_filter = ('utype', 'is_approved', 'is_staff')
    search_fields = ('username', 'email')
    ordering = ('username',)
    
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('utype', 'is_approved')}),
    )

# 2. Company Admin
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'location', 'get_user_status', 'phone')
    list_filter = ('location',)
    search_fields = ('name', 'email', 'location')
    actions = ['approve_companies']

    def get_user_status(self, obj):
        return obj.user.is_approved
    get_user_status.short_description = 'Approved'
    get_user_status.boolean = True

    def approve_companies(self, request, queryset):
        for company in queryset:
            company.user.is_approved = True
            company.user.save()
        self.message_user(request, "Selected companies have been approved.")
    approve_companies.short_description = "Approve selected companies"

# 3. Candidate Admin
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'qualification', 'experience')
    list_filter = ('qualification',)
    search_fields = ('name', 'email', 'extracted_skills')

# 4. Job Admin
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'location', 'last_date', 'salary')
    list_filter = ('company__location', 'last_date')
    search_fields = ('title', 'description', 'company__name')

    def location(self, obj):
        return obj.company.location

# 5. Application Admin
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('candidate', 'job', 'match_percentage', 'status', 'applied_at')
    list_filter = ('status', 'match_percentage', 'applied_at')
    search_fields = ('candidate__name', 'job__title')
    readonly_fields = ('match_percentage', 'personality_score')

# 6. Feedback Admin
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('subject', 'candidate', 'created_at', 'is_resolved')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('subject', 'message', 'candidate__name')
    readonly_fields = ('candidate', 'subject', 'message', 'created_at')
    actions = ['mark_resolved']

    def mark_resolved(self, request, queryset):
        queryset.update(is_resolved=True)
        self.message_user(request, "Selected feedbacks marked as resolved.")
    mark_resolved.short_description = "Mark selected as resolved"

# Register models
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Company, CompanyAdmin)
admin.site.register(Candidate, CandidateAdmin)
admin.site.register(Job, JobAdmin)
admin.site.register(Application, ApplicationAdmin)
admin.site.register(Feedback, FeedbackAdmin)