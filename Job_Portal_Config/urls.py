from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core_app import views # Import views for the landing page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'), # Landing Page
    path('accounts/login/', views.login_view, name='login'), # Custom Login
    path('accounts/logout/', views.logout_view, name='logout'),
    path('', include('core_app.urls')), # Include app URLs
]

# This is required to serve uploaded resumes during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)