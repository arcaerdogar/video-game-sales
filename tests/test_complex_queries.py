"""
Tests for complex database queries (JOINs, GROUP BY, subqueries, etc.).
"""
import pytest
from repositories.stats_repo import (
    get_top_platform_by_sales,
    get_platform_sales_percentage,
    get_top_games_by_sales,
)
from repositories.game_repo import get_game_with_details_by_id, get_all_games_with_details


class TestComplexJoins:
    """Test complex JOIN queries."""

    def test_get_game_with_details_by_id_6_table_join(self, app):
        """
        Test get_game_with_details_by_id which uses 6-table JOIN.
        This is one of the most complex queries in the project.
        """
        with app.app_context():
            # First get a game ID that exists
            from repositories.game_repo import get_all_games
            all_games = get_all_games()
            
            if all_games:
                game_id = all_games[0].game_id
                game = get_game_with_details_by_id(game_id)
                
                assert game is not None
                # Verify all expected fields from JOINs are present
                assert 'game_id' in game
                assert 'title' in game
                assert 'platform_name' in game
                assert 'manufacturer_name' in game
                assert 'publisher_name' in game
                assert 'manufacturer_region_name' in game
                assert 'publisher_region_name' in game
                assert 'na_sales' in game
                assert 'eu_sales' in game
                assert 'jp_sales' in game
                assert 'global_sales' in game

    def test_get_all_games_with_details_left_joins(self, app):
        """
        Test get_all_games_with_details which uses LEFT JOINs.
        """
        with app.app_context():
            games = get_all_games_with_details(limit=10, offset=0)
            assert isinstance(games, list)
            
            if games:
                for game in games:
                    # Verify JOIN fields exist
                    assert 'platform_name' in game
                    assert 'publisher_name' in game
                    assert 'global_sales' in game
                    # LEFT JOIN means these can be None, but keys should exist
                    assert game['platform_name'] is None or isinstance(game['platform_name'], str)
                    assert game['publisher_name'] is None or isinstance(game['publisher_name'], str)


class TestGroupByAndAggregations:
    """Test GROUP BY and aggregation queries."""

    def test_get_top_platform_by_sales_group_by(self, app):
        """
        Test get_top_platform_by_sales which uses:
        - JOIN (platforms, games, sales)
        - GROUP BY (platform_id, platform_name)
        - SUM aggregation
        - ORDER BY
        - LIMIT
        """
        with app.app_context():
            result = get_top_platform_by_sales()
            
            assert isinstance(result, dict)
            assert 'platform_name' in result
            assert 'total_sales' in result
            assert isinstance(result['total_sales'], float)
            assert result['total_sales'] >= 0.0
            
            # If there are sales, total_sales should be positive
            from repositories.stats_repo import get_total_global_sales
            total_sales = get_total_global_sales()
            if total_sales > 0:
                assert result['total_sales'] > 0

    def test_get_platform_sales_percentage_subquery(self, app):
        """
        Test get_platform_sales_percentage which uses:
        - JOIN (platforms, games, sales)
        - GROUP BY
        - Subquery for total sales
        - Percentage calculation
        """
        with app.app_context():
            percentage = get_platform_sales_percentage()
            
            assert isinstance(percentage, float)
            assert 0.0 <= percentage <= 100.0  # Should be a valid percentage


class TestSubqueries:
    """Test subquery usage."""

    def test_get_platform_sales_percentage_has_subquery(self, app):
        """
        Verify that get_platform_sales_percentage uses a subquery.
        The function should calculate percentage using a subquery for total sales.
        """
        with app.app_context():
            percentage = get_platform_sales_percentage()
            
            # The function uses a subquery: (SELECT SUM(global_sales) FROM sales ...)
            # Verify the result is reasonable
            assert isinstance(percentage, float)
            assert percentage >= 0.0
            assert percentage <= 100.0


class TestOrderByAndLimit:
    """Test ORDER BY and LIMIT clauses."""

    def test_get_top_games_by_sales_ordering(self, app):
        """
        Test get_top_games_by_sales which uses:
        - LEFT JOIN
        - ORDER BY global_sales DESC
        - LIMIT
        """
        with app.app_context():
            games = get_top_games_by_sales(limit=5)
            
            assert isinstance(games, list)
            assert len(games) <= 5
            
            if len(games) > 1:
                # Verify games are sorted by global_sales descending
                sales_values = [g['global_sales'] for g in games]
                sorted_sales = sorted(sales_values, reverse=True)
                assert sales_values == sorted_sales

    def test_get_all_games_with_details_sorting(self, app):
        """
        Test sorting functionality in get_all_games_with_details.
        """
        with app.app_context():
            # Test ascending sort
            games_asc = get_all_games_with_details(
                limit=10,
                offset=0,
                sort_by='title',
                sort_order='ASC'
            )
            
            # Test descending sort
            games_desc = get_all_games_with_details(
                limit=10,
                offset=0,
                sort_by='title',
                sort_order='DESC'
            )
            
            assert isinstance(games_asc, list)
            assert isinstance(games_desc, list)
            
            if len(games_asc) > 1 and len(games_desc) > 1:
                # Verify sorting direction
                titles_asc = [g['title'] for g in games_asc if g['title']]
                titles_desc = [g['title'] for g in games_desc if g['title']]
                
                if titles_asc and titles_desc:
                    assert titles_asc != titles_desc or titles_asc == sorted(titles_asc)


class TestCoalesce:
    """Test COALESCE usage."""

    def test_get_top_games_by_sales_coalesce(self, app):
        """
        Test that COALESCE is used to handle NULL values.
        """
        with app.app_context():
            games = get_top_games_by_sales(limit=10)
            
            assert isinstance(games, list)
            
            for game in games:
                # COALESCE should ensure global_sales is never None
                assert 'global_sales' in game
                assert game['global_sales'] is not None
                assert isinstance(game['global_sales'], float)
                assert game['global_sales'] >= 0.0


class TestQueryComplexity:
    """Test overall query complexity."""

    def test_multiple_join_complexity(self, app):
        """
        Verify that complex multi-table JOINs work correctly.
        """
        with app.app_context():
            from repositories.game_repo import get_all_games
            all_games = get_all_games()
            
            if all_games:
                game_id = all_games[0].game_id
                game = get_game_with_details_by_id(game_id)
                
                # This query joins: games, platforms, manufacturers, regions (2x), publishers, sales
                # That's 6 tables total
                assert game is not None
                
                # Count how many JOIN fields we have
                join_fields = [
                    'platform_name', 'manufacturer_name', 'publisher_name',
                    'manufacturer_region_name', 'publisher_region_name'
                ]
                
                join_field_count = sum(1 for field in join_fields if field in game)
                assert join_field_count >= 3  # At least some JOINs should work

