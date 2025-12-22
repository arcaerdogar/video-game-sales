"""
Tests for validation utilities.
"""
import pytest
from utils.validation import (
    safe_int,
    safe_float,
    validate_game_title,
    validate_genre,
    validate_release_year,
    validate_sales_value,
    validate_name,
    validate_founded_year,
    validate_website,
    validate_num_employees,
    validate_region_fields,
    validate_game_id,
    validate_platform_id,
    validate_publisher_id,
    validate_manufacturer_id,
    validate_region_id,
    validate_generation,
)


class TestSafeConversions:
    """Test safe type conversion functions."""

    def test_safe_int_valid(self):
        assert safe_int("123") == 123
        assert safe_int(123) == 123
        assert safe_int("123.5") == 123

    def test_safe_int_invalid(self):
        assert safe_int("abc") is None
        assert safe_int(None) is None
        assert safe_int("") is None

    def test_safe_int_with_default(self):
        assert safe_int("abc", default=0) == 0
        assert safe_int(None, default=999) == 999

    def test_safe_float_valid(self):
        assert safe_float("123.5") == 123.5
        assert safe_float(123.5) == 123.5
        assert safe_float("123") == 123.0

    def test_safe_float_invalid(self):
        assert safe_float("abc") is None
        assert safe_float(None) is None
        assert safe_float("") is None

    def test_safe_float_with_default(self):
        assert safe_float("abc", default=0.0) == 0.0
        assert safe_float(None, default=99.9) == 99.9


class TestGameValidation:
    """Test game-related validation functions."""

    def test_validate_game_title_valid(self):
        is_valid, error = validate_game_title("Test Game")
        assert is_valid is True
        assert error == ""

    def test_validate_game_title_empty(self):
        is_valid, error = validate_game_title("")
        assert is_valid is False
        assert "required" in error.lower()

    def test_validate_game_title_too_long(self):
        long_title = "A" * 256
        is_valid, error = validate_game_title(long_title)
        assert is_valid is False
        assert "too long" in error.lower()

    def test_validate_genre_valid(self):
        is_valid, error = validate_genre("Action")
        assert is_valid is True
        assert error == ""

    def test_validate_genre_empty(self):
        is_valid, error = validate_genre("")
        assert is_valid is False
        assert "required" in error.lower()

    def test_validate_release_year_valid(self):
        is_valid, error = validate_release_year(2020)
        assert is_valid is True
        assert error == ""

    def test_validate_release_year_none(self):
        is_valid, error = validate_release_year(None)
        assert is_valid is True  # Year is optional
        assert error == ""

    def test_validate_release_year_too_early(self):
        is_valid, error = validate_release_year(1969)
        assert is_valid is False
        assert "1970" in error

    def test_validate_release_year_too_late(self):
        is_valid, error = validate_release_year(2031)
        assert is_valid is False
        assert "2030" in error

    def test_validate_sales_value_valid(self):
        is_valid, error = validate_sales_value(1.5, "NA Sales")
        assert is_valid is True
        assert error == ""

    def test_validate_sales_value_none(self):
        is_valid, error = validate_sales_value(None, "NA Sales")
        assert is_valid is True  # Sales are optional
        assert error == ""

    def test_validate_sales_value_negative(self):
        is_valid, error = validate_sales_value(-1.0, "NA Sales")
        assert is_valid is False
        assert "negative" in error.lower()

    def test_validate_sales_value_too_high(self):
        is_valid, error = validate_sales_value(1001.0, "NA Sales")
        assert is_valid is False
        assert "too high" in error.lower()


class TestNameValidation:
    """Test name validation functions."""

    def test_validate_name_valid(self):
        is_valid, error = validate_name("Test Name", "Field Name")
        assert is_valid is True
        assert error == ""

    def test_validate_name_empty(self):
        is_valid, error = validate_name("", "Field Name")
        assert is_valid is False
        assert "required" in error.lower()

    def test_validate_name_too_long(self):
        long_name = "A" * 256
        is_valid, error = validate_name(long_name, "Field Name", max_length=255)
        assert is_valid is False
        assert "too long" in error.lower()


class TestYearValidation:
    """Test year validation functions."""

    def test_validate_founded_year_valid(self):
        is_valid, error = validate_founded_year(2000)
        assert is_valid is True
        assert error == ""

    def test_validate_founded_year_none(self):
        is_valid, error = validate_founded_year(None)
        assert is_valid is True  # Founded year is optional
        assert error == ""

    def test_validate_founded_year_too_early(self):
        is_valid, error = validate_founded_year(1799)
        assert is_valid is False
        assert "1800" in error

    def test_validate_founded_year_too_late(self):
        is_valid, error = validate_founded_year(2031)
        assert is_valid is False
        assert "2030" in error


class TestWebsiteValidation:
    """Test website URL validation."""

    def test_validate_website_valid(self):
        is_valid, error = validate_website("https://example.com")
        assert is_valid is True
        assert error == ""

    def test_validate_website_none(self):
        is_valid, error = validate_website(None)
        assert is_valid is True  # Website is optional
        assert error == ""

    def test_validate_website_empty(self):
        is_valid, error = validate_website("")
        assert is_valid is True  # Website is optional
        assert error == ""

    def test_validate_website_invalid(self):
        is_valid, error = validate_website("not-a-url")
        assert is_valid is False
        assert "invalid" in error.lower()


class TestIDValidation:
    """Test ID validation functions."""

    def test_validate_game_id_valid(self):
        is_valid, error = validate_game_id(1)
        assert is_valid is True
        assert error == ""

    def test_validate_game_id_none(self):
        is_valid, error = validate_game_id(None)
        assert is_valid is False
        assert "required" in error.lower()

    def test_validate_game_id_zero(self):
        is_valid, error = validate_game_id(0)
        assert is_valid is False
        assert "positive" in error.lower()

    def test_validate_platform_id_valid(self):
        is_valid, error = validate_platform_id(1)
        assert is_valid is True
        assert error == ""

    def test_validate_platform_id_none(self):
        is_valid, error = validate_platform_id(None)
        assert is_valid is True  # Platform ID is optional
        assert error == ""

    def test_validate_platform_id_zero(self):
        is_valid, error = validate_platform_id(0)
        assert is_valid is False
        assert "positive" in error.lower()


class TestOtherValidation:
    """Test other validation functions."""

    def test_validate_num_employees_valid(self):
        is_valid, error = validate_num_employees(1000)
        assert is_valid is True
        assert error == ""

    def test_validate_num_employees_negative(self):
        is_valid, error = validate_num_employees(-1)
        assert is_valid is False
        assert "negative" in error.lower()

    def test_validate_generation_valid(self):
        is_valid, error = validate_generation(7)
        assert is_valid is True
        assert error == ""

    def test_validate_generation_invalid(self):
        is_valid, error = validate_generation(21)
        assert is_valid is False
        assert "between" in error.lower()

    def test_validate_region_fields_valid(self):
        is_valid, error = validate_region_fields("Test Region", "Test Continent", "TST")
        assert is_valid is True
        assert error == ""

    def test_validate_region_fields_empty_continent(self):
        is_valid, error = validate_region_fields("Test Region", "", "TST")
        assert is_valid is False
        assert "required" in error.lower()

