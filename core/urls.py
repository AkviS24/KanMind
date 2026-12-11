"""
URL configuration for core project.

The `urlpatterns` list routes URLs to views.
"""

from django.contrib import admin
from django.urls import include, path, re_path

from core.frontend import frontend_file, static_file
from core.health import health_check

urlpatterns = [
    path("health/", health_check, name="health"),
    path("internal/health/", health_check, name="internal-health"),
    path("admin/", admin.site.urls),
    path("api/", include("auth_app.api.urls")),
    path("api/", include("board_app.api.urls")),
    path("api/", include("task_app.api.urls")),
    path(
        "kanmind-demo-api/static/<path:requested_path>",
        static_file,
        name="demo-static",
    ),
    path("static/<path:requested_path>", static_file, name="static"),
    re_path(r"^(?P<requested_path>.*)$", frontend_file, name="frontend"),
]
