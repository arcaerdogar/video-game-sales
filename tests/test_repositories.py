"""
Tests for repository functions.
"""
import pytest
from config.db import get_db
from repositories.game_repo import (
    get_game_by_id,
    get_all_games,
    get_games_count,
    get_all_games_with_details,
)
from repositories.stats_repo import (
    get_total_games_count,
    get_total_global_sales,
    get_top_platform_by_sales,
    get_top_games_by_sales,
)


class TestGameRepository:
    """Test game repository functions."""

    def test_get_all_games(self, app):
        """Test getting all games."""
        with app.app_context():
            games = get_all_games()
            assert isinstance(games, list)
            # If database has games, check structure
            if games:
                assert hasattr(games[0], 'game_id')
                assert hasattr(games[0], 'title')

    def test_get_game_by_id_existing(self, app):
        """Test getting an existing game by ID."""
        with app.app_context():
            # First get all games to find an existing ID
            all_games = get_all_games()
            if all_games:
                game_id = all_games[0].game_id
                game = get_game_by_id(game_id)
                assert game is not None
                assert game.game_id == game_id

    def test_get_game_by_id_nonexistent(self, app):
        """Test getting a non-existent game by ID."""
        with app.app_context():
            game = get_game_by_id(999999)
            assert game is None

    def test_get_games_count(self, app):
        """Test getting games count."""
        with app.app_context():
            count = get_games_count()
            assert isinstance(count, int)
            assert count >= 0

    def test_get_all_games_with_details(self, app):
        """Test getting games with details (JOIN query)."""
        with app.app_context():
            games = get_all_games_with_details(limit=10, offset=0)
            assert isinstance(games, list)
            # If games exist, check structure
            if games:
                game = games[0]
                assert 'game_id' in game
                assert 'title' in game
                assert 'platform_name' in game
                assert 'publisher_name' in game
                assert 'global_sales' in game


class TestStatsRepository:
    """Test statistics repository functions."""

    def test_get_total_games_count(self, app):
        """Test getting total games count."""
        with app.app_context():
            count = get_total_games_count()
            assert isinstance(count, int)
            assert count >= 0

    def test_get_total_global_sales(self, app):
        """Test getting total global sales."""
        with app.app_context():
            total = get_total_global_sales()
            assert isinstance(total, float)
            assert total >= 0.0

    def test_get_top_platform_by_sales(self, app):
        """Test getting top platform by sales (complex query with JOIN and GROUP BY)."""
        with app.app_context():
            result = get_top_platform_by_sales()
            assert isinstance(result, dict)
            assert 'platform_name' in result
            assert 'total_sales' in result
            assert isinstance(result['total_sales'], float)
            assert result['total_sales'] >= 0.0

    def test_get_top_games_by_sales(self, app):
        """Test getting top games by sales (complex query with LEFT JOIN)."""
        with app.app_context():
            games = get_top_games_by_sales(limit=5)
            assert isinstance(games, list)
            assert len(games) <= 5
            # If games exist, check structure
            if games:
                game = games[0]
                assert 'game_id' in game
                assert 'title' in game
                assert 'platform_name' in game
                assert 'global_sales' in game
                assert isinstance(game['global_sales'], float)


class TestComplexQueries:
    """Test complex query functions."""

    def test_get_all_games_with_details_join(self, app):
        """Test that get_all_games_with_details uses JOINs correctly."""
        with app.app_context():
            games = get_all_games_with_details(limit=5, offset=0)
            assert isinstance(games, list)
            # Verify that JOIN worked - platform_name and publisher_name should be present
            if games:
                for game in games:
                    # These fields come from JOINs
                    assert 'platform_name' in game
                    assert 'publisher_name' in game
                    # platform_name can be None if LEFT JOIN returns NULL
                    # but the key should exist

    def test_get_all_games_with_details_filtering(self, app):
        """Test filtering in get_all_games_with_details."""
        with app.app_context():
            # Test with genre filter
            games = get_all_games_with_details(
                limit=10,
                offset=0,
                genre="Action"
            )
            assert isinstance(games, list)
            # If games exist, verify they match the filter
            if games:
                for game in games:
                    assert game['genre'] == "Action"

    def test_get_all_games_with_details_sorting(self, app):
        """Test sorting in get_all_games_with_details."""
        with app.app_context():
            # Test sorting by release_year DESC
            games = get_all_games_with_details(
                limit=10,
                offset=0,
                sort_by='release_year',
                sort_order='DESC'
            )
            assert isinstance(games, list)
            # If we have multiple games, verify sorting
            if len(games) > 1:
                years = [g['release_year'] for g in games if g['release_year']]
                if len(years) > 1:
                    # Check if sorted descending (allowing None values)
                    sorted_years = sorted([y for y in years if y], reverse=True)
                    assert years[:len(sorted_years)] == sorted_years

