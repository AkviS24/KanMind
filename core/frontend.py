"""Securely serve the KanMind demo frontend and collected Django static files."""

import mimetypes
from pathlib import Path

from django.conf import settings
from django.http import FileResponse, Http404
from django.views.decorators.http import require_safe


def _serve_file(root, requested_path):
    """Serve one regular file contained in the configured root directory."""
    root = Path(root).resolve()
    parts = Path(requested_path).parts

    if any(part.startswith(".") or part == ".." for part in parts):
        raise Http404

    candidate = root.joinpath(*parts)
    if not requested_path or requested_path.endswith("/"):
        candidate = candidate / "index.html"

    try:
        resolved = candidate.resolve(strict=True)
        resolved.relative_to(root)
    except (OSError, ValueError):
        raise Http404 from None

    if not resolved.is_file():
        raise Http404

    content_type, _ = mimetypes.guess_type(resolved.name)
    return FileResponse(
        resolved.open("rb"),
        content_type=content_type or "application/octet-stream",
    )


@require_safe
def frontend_file(request, requested_path=""):
    """Serve a frontend file without exposing files outside FRONTEND_ROOT."""
    return _serve_file(settings.FRONTEND_ROOT, requested_path)


@require_safe
def static_file(request, requested_path):
    """Serve a collected static file without directory listing or path traversal."""
    return _serve_file(settings.STATIC_ROOT, requested_path)
