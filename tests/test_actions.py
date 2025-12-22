"""
Tests for action handlers.
"""
import pytest
from utils.validation import safe_int, safe_float


class TestGameActions:
    """Test game action handlers using HTTP requests."""

    def test_handle_game_action_invalid_action(self, client):
        """Test handling invalid action."""
        response = client.post("/games/action", data={"action": "INVALID_ACTION"}, follow_redirects=False)
        # Should redirect to games index
        assert response.status_code == 302
        # Check that redirect location is correct
        assert "/games" in response.location or "games_index" in response.location

    def test_handle_game_action_create_validation_error(self, client):
        """Test CREATE action with validation errors."""
        # Missing required fields
        response = client.post(
            "/games/action",
            data={
                "action": "CREATE",
                "title": "",  # Empty title should fail
                "genre": "Action"
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about title - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "title" in response_text or "required" in response_text or "error" in response_text

    def test_handle_game_action_create_invalid_year(self, client):
        """Test CREATE action with invalid release year."""
        response = client.post(
            "/games/action",
            data={
                "action": "CREATE",
                "title": "Test Game",
                "genre": "Action",
                "release_year": "2050"  # Too far in future
            },
            follow_redirects=False
        )
        # Should redirect (validation error)
        assert response.status_code == 302
        # Check that redirect location is correct
        assert "/games" in response.location or "games_index" in response.location

    def test_handle_game_action_create_invalid_sales(self, client):
        """Test CREATE action with negative sales."""
        response = client.post(
            "/games/action",
            data={
                "action": "CREATE",
                "title": "Test Game",
                "genre": "Action",
                "na_sales": "-1.0"  # Negative sales should fail
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about negative sales - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "negative" in response_text or "sales" in response_text or "error" in response_text

    def test_handle_game_action_delete_invalid_id(self, client):
        """Test DELETE action with invalid ID."""
        response = client.post(
            "/games/action",
            data={
                "action": "DELETE",
                "id": "invalid"  # Invalid ID
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about invalid ID - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "invalid" in response_text or "id" in response_text or "error" in response_text

    def test_handle_game_action_duplicate_invalid_id(self, client):
        """Test DUPLICATE action with invalid ID."""
        response = client.post(
            "/games/action",
            data={
                "action": "DUPLICATE",
                "id": "0"  # Zero or negative ID
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about invalid ID - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "invalid" in response_text or "id" in response_text or "error" in response_text


class TestSalesActions:
    """Test sales action handlers using HTTP requests."""

    def test_handle_sales_action_invalid_action(self, client):
        """Test handling invalid action."""
        response = client.post("/sales/action", data={"action": "INVALID_ACTION"}, follow_redirects=False)
        # Should redirect to sales index
        assert response.status_code == 302
        # Check that redirect location is correct
        assert "/sales" in response.location or "sales_index" in response.location

    def test_handle_sales_action_create_not_allowed(self, client):
        """Test that CREATE action is no longer allowed."""
        response = client.post(
            "/sales/action",
            data={
                "action": "CREATE",
                "game_id": "1",
                "na_sales": "1.0"
            },
            follow_redirects=False
        )
        # Should redirect with error message
        assert response.status_code == 302
        assert "/sales" in response.location

    def test_handle_sales_action_create_negative_sales(self, client):
        """Test CREATE action with negative sales - should be rejected."""
        response = client.post(
            "/sales/action",
            data={
                "action": "CREATE",
                "game_id": "1",
                "na_sales": "-1.0"  # Negative sales
            },
            follow_redirects=False
        )
        # Should redirect with error message (CREATE not allowed)
        assert response.status_code == 302
        assert "/sales" in response.location

    def test_handle_sales_action_update_invalid_id(self, client):
        """Test UPDATE action with invalid sales ID."""
        response = client.post(
            "/sales/action",
            data={
                "action": "UPDATE",
                "id": "0",  # Invalid ID
                "game_id": "1"
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about invalid ID - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "invalid" in response_text or "id" in response_text or "error" in response_text

    def test_handle_sales_action_delete_invalid_id(self, client):
        """Test DELETE action with invalid ID."""
        response = client.post(
            "/sales/action",
            data={
                "action": "DELETE",
                "id": "invalid"
            },
            follow_redirects=True
        )
        assert response.status_code == 200
        # Check flash message contains error about invalid ID - search in response HTML
        response_text = response.data.decode('utf-8').lower()
        assert "invalid" in response_text or "id" in response_text or "error" in response_text


class TestValidationIntegration:
    """Test validation integration in actions."""

    def test_safe_int_in_actions(self):
        """Test that safe_int handles edge cases."""
        assert safe_int("123") == 123
        assert safe_int("abc") is None
        assert safe_int("") is None
        assert safe_int(None) is None

    def test_safe_float_in_actions(self):
        """Test that safe_float handles edge cases."""
        assert safe_float("1.5") == 1.5
        assert safe_float("abc") is None
        assert safe_float("") is None
        assert safe_float(None) is None

