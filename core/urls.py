"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include, re_path

from core.health import health_check
from core.frontend import frontend_file, static_file

urlpatterns = [
    path('health/', health_check, name='health'),
    path('internal/health/', health_check, name='internal-health'),
    path('admin/', admin.site.urls),
    path('api/', include('auth_app.api.urls')),
    path('api/', include('board_app.api.urls')),
    path('api/', include('task_app.api.urls')),
    path('kanmind-demo-api/static/<path:requested_path>', static_file, name='demo-static'),
    path('static/<path:requested_path>', static_file, name='static'),
    re_path(r'^(?P<requested_path>.*)]
, frontend_file, name='frontend'),
]
