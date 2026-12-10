from unittest.mock import patch

from django.db import DatabaseError
from django.test import TestCase, override_settings

from rest_framework import status


@override_settings(SECURE_SSL_REDIRECT=False)
class HealthCheckTests(TestCase):
    """Test the private application readiness endpoints."""

    def test_internal_health_check_returns_ok_when_database_is_available(self):
        """Report readiness when the database accepts a query."""
        response = self.client.get("/internal/health/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_health_alias_returns_ok_when_database_is_available(self):
        """Keep the host-agent healthcheck path available."""
        response = self.client.get("/health/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), {"status": "ok"})

    @patch(
        "core.health.connections",
    )
    def test_health_check_returns_service_unavailable(self, mock_connections):
        """Do not report readiness when the database is unavailable."""
        mock_connections.__getitem__.return_value.cursor.side_effect = (
            DatabaseError("Database unavailable")
        )

        response = self.client.get("/internal/health/")

        self.assertEqual(
            response.status_code,
            status.HTTP_503_SERVICE_UNAVAILABLE,
        )
        self.assertEqual(response.json(), {"status": "unavailable"})
        mock_connections.__getitem__.return_value.cursor.assert_called_once()

    def test_health_check_rejects_post_requests(self):
        """Keep the readiness endpoint read-only."""
        response = self.client.post("/internal/health/")

        self.assertEqual(
            response.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        )
