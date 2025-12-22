"""
Tests for successful action handlers (CREATE, UPDATE, DELETE).
Note: These tests use transactions that are rolled back after each test.
"""
import pytest


class TestGameActionsSuccess:
    """Test successful game action handlers."""

    def test_create_game_success(self, authenticated_client, app):
        """Test successful CREATE game action."""
        with app.app_context():
            # Get valid platform and publisher IDs
            from repositories.platform_repo import get_all_platforms
            from repositories.publishers_repo import get_all_publishers
            
            platforms = get_all_platforms(limit=1, offset=0)
            publishers = get_all_publishers(limit=1, offset=0)
            
            if platforms and publishers:
                platform_id = platforms[0].platform_id
                publisher_id = publishers[0].publisher_id
                
                response = authenticated_client.post(
                    "/games/action",
                    data={
                        "action": "CREATE",
                        "title": "Test Game for Testing",
                        "genre": "Action",
                        "release_year": "2020",
                        "platform_id": str(platform_id),
                        "publisher_id": str(publisher_id),
                    },
                    follow_redirects=False
                )
                # Should redirect to game show page
                assert response.status_code == 302
                assert "/games/" in response.location

    def test_update_game_success(self, authenticated_client, app):
        """Test successful UPDATE game action."""
        with app.app_context():
            from repositories.game_repo import get_all_games
            from repositories.platform_repo import get_all_platforms
            from repositories.publishers_repo import get_all_publishers
            
            games = get_all_games()
            platforms = get_all_platforms(limit=1, offset=0)
            publishers = get_all_publishers(limit=1, offset=0)
            
            if games and platforms and publishers:
                game_id = games[0].game_id
                platform_id = platforms[0].platform_id
                publisher_id = publishers[0].publisher_id
                
                response = authenticated_client.post(
                    "/games/action",
                    data={
                        "action": "UPDATE",
                        "id": str(game_id),
                        "title": "Updated Test Game",
                        "genre": "Adventure",
                        "release_year": "2021",
                        "platform_id": str(platform_id),
                        "publisher_id": str(publisher_id),
                    },
                    follow_redirects=False
                )
                # Should redirect to game show page
                assert response.status_code == 302
                assert f"/games/{game_id}" in response.location

    def test_delete_game_success(self, authenticated_client, app):
        """Test successful DELETE game action."""
        with app.app_context():
            from repositories.game_repo import get_all_games
            
            games = get_all_games()
            if games:
                game_id = games[0].game_id
                
                response = authenticated_client.post(
                    "/games/action",
                    data={
                        "action": "DELETE",
                        "id": str(game_id),
                    },
                    follow_redirects=False
                )
                # Should redirect to games index
                assert response.status_code == 302
                assert "/games" in response.location or "games_index" in response.location


class TestSalesActionsSuccess:
    """Test successful sales action handlers."""

    def test_create_sales_not_allowed(self, authenticated_client, app):
        """Test that CREATE sales action is no longer allowed."""
        with app.app_context():
            from repositories.game_repo import get_all_games
            
            games = get_all_games()
            if games:
                game_id = games[0].game_id
                
                response = authenticated_client.post(
                    "/sales/action",
                    data={
                        "action": "CREATE",
                        "game_id": str(game_id),
                        "na_sales": "1.5",
                        "eu_sales": "1.2",
                        "jp_sales": "0.8",
                        "other_sales": "0.5",
                    },
                    follow_redirects=False
                )
                # Should redirect with error message
                assert response.status_code == 302
                assert "/sales" in response.location

    def test_update_sales_success(self, authenticated_client, app):
        """Test successful UPDATE sales action."""
        with app.app_context():
            from repositories.sales_repo import get_all_sales
            from repositories.game_repo import get_all_games
            
            sales = get_all_sales(limit=1, offset=0)
            games = get_all_games()
            
            if sales and games:
                sales_id = sales[0]['sales_id']
                game_id = games[0].game_id
                
                response = authenticated_client.post(
                    "/sales/action",
                    data={
                        "action": "UPDATE",
                        "id": str(sales_id),
                        "game_id": str(game_id),
                        "na_sales": "2.0",
                        "eu_sales": "1.5",
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302

    def test_delete_sales_not_allowed(self, authenticated_client, app):
        """Test that DELETE sales action is no longer allowed."""
        with app.app_context():
            from repositories.sales_repo import get_all_sales
            
            sales = get_all_sales(limit=1, offset=0)
            if sales:
                sales_id = sales[0]['sales_id']
                
                response = authenticated_client.post(
                    "/sales/action",
                    data={
                        "action": "DELETE",
                        "id": str(sales_id),
                    },
                    follow_redirects=False
                )
                # Should redirect with error message
                assert response.status_code == 302
                assert "/sales" in response.location


class TestPlatformActionsSuccess:
    """Test successful platform action handlers."""

    def test_create_platform_success(self, authenticated_client, app):
        """Test successful CREATE platform action."""
        with app.app_context():
            from repositories.manufacturer_repo import get_all_manufacturers
            
            manufacturers = get_all_manufacturers(limit=1, offset=0)
            if manufacturers:
                manufacturer_id = manufacturers[0].manufacturer_id
                
                response = authenticated_client.post(
                    "/platforms/action",
                    data={
                        "action": "CREATE",
                        "platform_name": "Test Platform",
                        "manufacturer_id": str(manufacturer_id),
                        "release_year": "2020",
                        "generation": "9",
                    },
                    follow_redirects=False
                )
                # Should redirect to platform show page
                assert response.status_code == 302
                # Location might be /platforms or /platforms/<id>
                assert "/platforms" in response.location

    def test_update_platform_success(self, authenticated_client, app):
        """Test successful UPDATE platform action."""
        with app.app_context():
            from repositories.platform_repo import get_all_platforms
            from repositories.manufacturer_repo import get_all_manufacturers
            
            platforms = get_all_platforms(limit=1, offset=0)
            manufacturers = get_all_manufacturers(limit=1, offset=0)
            
            if platforms and manufacturers:
                platform_id = platforms[0].platform_id
                manufacturer_id = manufacturers[0].manufacturer_id
                
                response = authenticated_client.post(
                    "/platforms/action",
                    data={
                        "action": "UPDATE",
                        "id": str(platform_id),
                        "platform_name": "Updated Test Platform",
                        "manufacturer_id": str(manufacturer_id),
                        "release_year": "2021",
                        "generation": "9",
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302

    def test_delete_platform_success(self, authenticated_client, app):
        """Test successful DELETE platform action."""
        with app.app_context():
            from repositories.platform_repo import get_all_platforms
            
            platforms = get_all_platforms(limit=1, offset=0)
            if platforms:
                platform_id = platforms[0].platform_id
                
                response = authenticated_client.post(
                    "/platforms/action",
                    data={
                        "action": "DELETE",
                        "id": str(platform_id),
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302


class TestPublisherActionsSuccess:
    """Test successful publisher action handlers."""

    def test_create_publisher_success(self, authenticated_client, app):
        """Test successful CREATE publisher action."""
        with app.app_context():
            from repositories.regions_repo import get_all_regions
            
            regions = get_all_regions(limit=1, offset=0)
            if regions:
                region_id = regions[0].region_id
                
                response = authenticated_client.post(
                    "/publishers/action",
                    data={
                        "action": "CREATE",
                        "publisher_name": "Test Publisher",
                        "headquarters_region_id": str(region_id),
                        "founded_year": "2000",
                        "website": "https://testpublisher.com",
                    },
                    follow_redirects=False
                )
                # Should redirect to publisher show page
                assert response.status_code == 302
                # Location might be /publishers or /publishers/<id>
                assert "/publishers" in response.location

    def test_update_publisher_success(self, authenticated_client, app):
        """Test successful UPDATE publisher action."""
        with app.app_context():
            from repositories.publishers_repo import get_all_publishers
            from repositories.regions_repo import get_all_regions
            
            publishers = get_all_publishers(limit=1, offset=0)
            regions = get_all_regions(limit=1, offset=0)
            
            if publishers and regions:
                publisher_id = publishers[0].publisher_id
                region_id = regions[0].region_id
                
                response = authenticated_client.post(
                    "/publishers/action",
                    data={
                        "action": "UPDATE",
                        "id": str(publisher_id),
                        "publisher_name": "Updated Test Publisher",
                        "headquarters_region_id": str(region_id),
                        "founded_year": "2001",
                        "website": "https://updatedtestpublisher.com",
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302

    def test_delete_publisher_success(self, authenticated_client, app):
        """Test successful DELETE publisher action."""
        with app.app_context():
            from repositories.publishers_repo import get_all_publishers
            
            publishers = get_all_publishers(limit=1, offset=0)
            if publishers:
                publisher_id = publishers[0].publisher_id
                
                response = authenticated_client.post(
                    "/publishers/action",
                    data={
                        "action": "DELETE",
                        "id": str(publisher_id),
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302


class TestManufacturerActionsSuccess:
    """Test successful manufacturer action handlers."""

    def test_create_manufacturer_success(self, authenticated_client, app):
        """Test successful CREATE manufacturer action."""
        with app.app_context():
            from repositories.regions_repo import get_all_regions
            
            regions = get_all_regions(limit=1, offset=0)
            if regions:
                region_id = regions[0].region_id
                
                response = authenticated_client.post(
                    "/manufacturers/action",
                    data={
                        "action": "CREATE",
                        "manufacturer_name": "Test Manufacturer",
                        "headquarters_region_id": str(region_id),
                        "founded_year": "1990",
                        "num_employees": "1000",
                    },
                    follow_redirects=False
                )
                # Should redirect to manufacturer show page
                assert response.status_code == 302
                # Location might be /manufacturers or /manufacturers/<id>
                assert "/manufacturers" in response.location

    def test_update_manufacturer_success(self, authenticated_client, app):
        """Test successful UPDATE manufacturer action."""
        with app.app_context():
            from repositories.manufacturer_repo import get_all_manufacturers
            from repositories.regions_repo import get_all_regions
            
            manufacturers = get_all_manufacturers(limit=1, offset=0)
            regions = get_all_regions(limit=1, offset=0)
            
            if manufacturers and regions:
                manufacturer_id = manufacturers[0].manufacturer_id
                region_id = regions[0].region_id
                
                response = authenticated_client.post(
                    "/manufacturers/action",
                    data={
                        "action": "UPDATE",
                        "id": str(manufacturer_id),
                        "manufacturer_name": "Updated Test Manufacturer",
                        "headquarters_region_id": str(region_id),
                        "founded_year": "1991",
                        "num_employees": "1500",
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302

    def test_delete_manufacturer_success(self, authenticated_client, app):
        """Test successful DELETE manufacturer action."""
        with app.app_context():
            from repositories.manufacturer_repo import get_all_manufacturers
            
            manufacturers = get_all_manufacturers(limit=1, offset=0)
            if manufacturers:
                manufacturer_id = manufacturers[0].manufacturer_id
                
                response = authenticated_client.post(
                    "/manufacturers/action",
                    data={
                        "action": "DELETE",
                        "id": str(manufacturer_id),
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302


class TestRegionActionsSuccess:
    """Test successful region action handlers."""

    def test_create_region_success(self, authenticated_client, app):
        """Test successful CREATE region action."""
        response = authenticated_client.post(
            "/regions/action",
            data={
                "action": "CREATE",
                "region_name": "Test Region",
                "continent": "Test Continent",
                "currency": "TST",
            },
            follow_redirects=False
        )
        # Should redirect to region show page
        assert response.status_code == 302
        # Location might be /regions or /regions/<id>
        assert "/regions" in response.location

    def test_update_region_success(self, authenticated_client, app):
        """Test successful UPDATE region action."""
        with app.app_context():
            from repositories.regions_repo import get_all_regions
            
            regions = get_all_regions(limit=1, offset=0)
            if regions:
                region_id = regions[0].region_id
                
                response = authenticated_client.post(
                    "/regions/action",
                    data={
                        "action": "UPDATE",
                        "id": str(region_id),
                        "region_name": "Updated Test Region",
                        "continent": "Updated Test Continent",
                        "currency": "UTS",
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302

    def test_delete_region_success(self, authenticated_client, app):
        """Test successful DELETE region action."""
        with app.app_context():
            from repositories.regions_repo import get_all_regions
            
            regions = get_all_regions(limit=1, offset=0)
            if regions:
                region_id = regions[0].region_id
                
                response = authenticated_client.post(
                    "/regions/action",
                    data={
                        "action": "DELETE",
                        "id": str(region_id),
                    },
                    follow_redirects=False
                )
                # Should redirect
                assert response.status_code == 302

