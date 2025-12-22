"""
Tests for route handlers (GET endpoints).
"""
import pytest


class TestGamesRoutes:
    """Test games route handlers."""

    def test_games_index_route(self, authenticated_client):
        """Test GET /games route."""
        response = authenticated_client.get("/games")
        assert response.status_code == 200
        assert b"Games" in response.data or b"games" in response.data.lower()

    def test_games_index_with_pagination(self, authenticated_client):
        """Test GET /games with pagination."""
        response = authenticated_client.get("/games?page=1")
        assert response.status_code == 200

    def test_games_index_with_filters(self, authenticated_client):
        """Test GET /games with filters."""
        response = authenticated_client.get("/games?genre=Action&platform_id=1")
        assert response.status_code == 200

    def test_games_show_route(self, authenticated_client, app):
        """Test GET /games/<id> route."""
        with app.app_context():
            from repositories.game_repo import get_all_games
            games = get_all_games()
            if games:
                game_id = games[0].game_id
                response = authenticated_client.get(f"/games/{game_id}")
                assert response.status_code == 200
                # Check that game title is in response
                game_title = str(games[0].title)  # Convert to string first
                assert game_title.encode('utf-8') in response.data or b"Game" in response.data

    def test_games_show_invalid_id(self, authenticated_client):
        """Test GET /games/<id> with invalid ID."""
        response = authenticated_client.get("/games/999999")
        # May redirect (302), show 404, or show 200 with error message
        assert response.status_code in [200, 302, 404]

    def test_games_new_route(self, authenticated_client):
        """Test GET /games/new route."""
        response = authenticated_client.get("/games/new")
        assert response.status_code == 200
        # Check that form elements are present
        assert b"form" in response.data.lower() or b"title" in response.data.lower()

    def test_games_edit_route(self, authenticated_client, app):
        """Test GET /games/<id>/edit route."""
        with app.app_context():
            from repositories.game_repo import get_all_games
            games = get_all_games()
            if games:
                game_id = games[0].game_id
                response = authenticated_client.get(f"/games/{game_id}/edit")
                assert response.status_code == 200
                # Check that form elements are present
                assert b"form" in response.data.lower() or b"edit" in response.data.lower()


class TestSalesRoutes:
    """Test sales route handlers."""

    def test_sales_index_route(self, authenticated_client):
        """Test GET /sales route."""
        response = authenticated_client.get("/sales")
        assert response.status_code == 200
        assert b"Sales" in response.data or b"sales" in response.data.lower()

    def test_sales_index_with_pagination(self, authenticated_client):
        """Test GET /sales with pagination."""
        response = authenticated_client.get("/sales?page=1")
        assert response.status_code == 200

    def test_sales_index_with_filters(self, authenticated_client):
        """Test GET /sales with filters."""
        response = authenticated_client.get("/sales?game_id=1")
        assert response.status_code == 200

    def test_sales_show_route(self, authenticated_client, app):
        """Test GET /sales/<id> route."""
        with app.app_context():
            from repositories.sales_repo import get_all_sales
            sales = get_all_sales(limit=10, offset=0)
            if sales:
                sales_id = sales[0]['sales_id']
                response = authenticated_client.get(f"/sales/{sales_id}")
                assert response.status_code == 200


    def test_sales_edit_route(self, authenticated_client, app):
        """Test GET /sales/<id>/edit route."""
        with app.app_context():
            from repositories.sales_repo import get_all_sales
            sales = get_all_sales(limit=10, offset=0)
            if sales:
                sales_id = sales[0]['sales_id']
                response = authenticated_client.get(f"/sales/{sales_id}/edit")
                assert response.status_code == 200


class TestPlatformsRoutes:
    """Test platforms route handlers."""

    def test_platforms_index_route(self, authenticated_client):
        """Test GET /platforms route."""
        response = authenticated_client.get("/platforms")
        assert response.status_code == 200
        assert b"Platform" in response.data or b"platform" in response.data.lower()

    def test_platforms_show_route(self, authenticated_client, app):
        """Test GET /platforms/<id> route."""
        with app.app_context():
            from repositories.platform_repo import get_all_platforms
            platforms = get_all_platforms(limit=10, offset=0)
            if platforms:
                platform_id = platforms[0].platform_id
                response = authenticated_client.get(f"/platforms/{platform_id}")
                assert response.status_code == 200

    def test_platforms_new_route(self, authenticated_client):
        """Test GET /platforms/new route."""
        response = authenticated_client.get("/platforms/new")
        assert response.status_code == 200


class TestPublishersRoutes:
    """Test publishers route handlers."""

    def test_publishers_index_route(self, authenticated_client):
        """Test GET /publishers route."""
        response = authenticated_client.get("/publishers")
        assert response.status_code == 200
        assert b"Publisher" in response.data or b"publisher" in response.data.lower()

    def test_publishers_show_route(self, authenticated_client, app):
        """Test GET /publishers/<id> route."""
        with app.app_context():
            from repositories.publishers_repo import get_all_publishers
            publishers = get_all_publishers(limit=10, offset=0)
            if publishers:
                publisher_id = publishers[0].publisher_id
                response = authenticated_client.get(f"/publishers/{publisher_id}")
                assert response.status_code == 200

    def test_publishers_new_route(self, authenticated_client):
        """Test GET /publishers/new route."""
        response = authenticated_client.get("/publishers/new")
        assert response.status_code == 200


class TestManufacturersRoutes:
    """Test manufacturers route handlers."""

    def test_manufacturers_index_route(self, authenticated_client):
        """Test GET /manufacturers route."""
        response = authenticated_client.get("/manufacturers")
        assert response.status_code == 200
        assert b"Manufacturer" in response.data or b"manufacturer" in response.data.lower()

    def test_manufacturers_show_route(self, authenticated_client, app):
        """Test GET /manufacturers/<id> route."""
        with app.app_context():
            from repositories.manufacturer_repo import get_all_manufacturers
            manufacturers = get_all_manufacturers(limit=10, offset=0)
            if manufacturers:
                manufacturer_id = manufacturers[0].manufacturer_id
                response = authenticated_client.get(f"/manufacturers/{manufacturer_id}")
                assert response.status_code == 200

    def test_manufacturers_new_route(self, authenticated_client):
        """Test GET /manufacturers/new route."""
        response = authenticated_client.get("/manufacturers/new")
        assert response.status_code == 200


class TestRegionsRoutes:
    """Test regions route handlers."""

    def test_regions_index_route(self, authenticated_client):
        """Test GET /regions route."""
        response = authenticated_client.get("/regions")
        assert response.status_code == 200
        assert b"Region" in response.data or b"region" in response.data.lower()

    def test_regions_show_route(self, authenticated_client, app):
        """Test GET /regions/<id> route."""
        with app.app_context():
            from repositories.regions_repo import get_all_regions
            regions = get_all_regions(limit=10, offset=0)
            if regions:
                region_id = regions[0].region_id
                response = authenticated_client.get(f"/regions/{region_id}")
                assert response.status_code == 200

    def test_regions_new_route(self, authenticated_client):
        """Test GET /regions/new route."""
        response = authenticated_client.get("/regions/new")
        assert response.status_code == 200


class TestAuthRoutes:
    """Test authentication route handlers."""

    def test_login_route(self, client):
        """Test GET /login route."""
        response = client.get("/login")
        assert response.status_code == 200
        assert b"login" in response.data.lower() or b"sign in" in response.data.lower()

    def test_register_route(self, client):
        """Test GET /register route."""
        response = client.get("/register")
        assert response.status_code == 200
        assert b"register" in response.data.lower() or b"sign up" in response.data.lower()

    def test_me_route_without_token(self, client):
        """Test GET /me route without token."""
        response = client.get("/me")
        # Should redirect to login (302) or return 401
        assert response.status_code in [401, 302]


class TestHomeRoute:
    """Test home route."""

    def test_home_route(self, client):
        """Test GET / route."""
        response = client.get("/")
        assert response.status_code == 200
        assert b"Dashboard" in response.data or b"Video Game" in response.data

    def test_healthcheck_route(self, client):
        """Test GET /healthcheck route."""
        response = client.get("/healthcheck")
        assert response.status_code == 200
        assert b"status" in response.data.lower() or b"ok" in response.data.lower()

