"""
Input validation utilities for the application.
Provides safe type conversion and validation functions.
"""

import re
from typing import Optional, Tuple


def safe_int(value: any, default: Optional[int] = None) -> Optional[int]:
    """
    Safely convert a value to integer.
    
    Args:
        value: Value to convert
        default: Default value if conversion fails
        
    Returns:
        Integer value or default/None
    """
    if value is None or value == "":
        return default
    
    try:
        return int(float(str(value)))
    except (ValueError, TypeError):
        return default


def safe_float(value: any, default: Optional[float] = None) -> Optional[float]:
    """
    Safely convert a value to float.
    
    Args:
        value: Value to convert
        default: Default value if conversion fails
        
    Returns:
        Float value or default/None
    """
    if value is None or value == "":
        return default
    
    try:
        return float(str(value))
    except (ValueError, TypeError):
        return default


def validate_game_title(title: str) -> Tuple[bool, str]:
    """
    Validate game title.
    
    Args:
        title: Game title to validate
        
    Returns:
        (is_valid, error_message)
    """
    if not title or not title.strip():
        return False, "Game title is required."
    
    title = title.strip()
    
    if len(title) > 255:
        return False, "Game title is too long (maximum 255 characters)."
    
    if len(title) < 1:
        return False, "Game title cannot be empty."
    
    return True, ""


def validate_genre(genre: str) -> Tuple[bool, str]:
    """
    Validate game genre.
    
    Args:
        genre: Genre to validate
        
    Returns:
        (is_valid, error_message)
    """
    if not genre or not genre.strip():
        return False, "Genre is required."
    
    genre = genre.strip()
    
    if len(genre) > 100:
        return False, "Genre is too long (maximum 100 characters)."
    
    return True, ""


def validate_release_year(year: Optional[int]) -> Tuple[bool, str]:
    """
    Validate release year.
    
    Args:
        year: Year to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if year is None:
        return True, ""  # Year is optional
    
    if year < 1970 or year > 2030:
        return False, "Release year must be between 1970 and 2030."
    
    return True, ""


def validate_sales_value(value: Optional[float], field_name: str = "Sales") -> Tuple[bool, str]:
    """
    Validate sales value (must be non-negative).
    
    Args:
        value: Sales value to validate (can be None)
        field_name: Name of the field for error message
        
    Returns:
        (is_valid, error_message)
    """
    if value is None:
        return True, ""  # Sales values are optional
    
    if value < 0:
        return False, f"{field_name} cannot be negative."
    
    if value > 1000:  # Reasonable upper limit (in millions)
        return False, f"{field_name} value seems too high (maximum 1000 million)."
    
    return True, ""


def validate_name(name: str, field_name: str, min_length: int = 1, max_length: int = 255) -> Tuple[bool, str]:
    """
    Validate a name field (platform, publisher, manufacturer, region).
    
    Args:
        name: Name to validate
        field_name: Name of the field for error messages
        min_length: Minimum length
        max_length: Maximum length
        
    Returns:
        (is_valid, error_message)
    """
    if not name or not name.strip():
        return False, f"{field_name} is required."
    
    name = name.strip()
    
    if len(name) < min_length:
        return False, f"{field_name} must be at least {min_length} character(s) long."
    
    if len(name) > max_length:
        return False, f"{field_name} is too long (maximum {max_length} characters)."
    
    return True, ""


def validate_founded_year(year: Optional[int]) -> Tuple[bool, str]:
    """
    Validate founded year (for publishers/manufacturers).
    
    Args:
        year: Year to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if year is None:
        return True, ""  # Founded year is optional
    
    if year < 1800 or year > 2030:
        return False, "Founded year must be between 1800 and 2030."
    
    return True, ""


def validate_website(website: Optional[str]) -> Tuple[bool, str]:
    """
    Validate website URL.
    
    Args:
        website: Website URL to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if not website or not website.strip():
        return True, ""  # Website is optional
    
    website = website.strip()
    
    # Basic URL validation
    url_pattern = re.compile(
        r'^https?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    
    if not url_pattern.match(website):
        # Also allow URLs without http:// prefix
        if not website.startswith(('http://', 'https://')):
            website = 'http://' + website
            if not url_pattern.match(website):
                return False, "Invalid website URL format."
        else:
            return False, "Invalid website URL format."
    
    if len(website) > 255:
        return False, "Website URL is too long (maximum 255 characters)."
    
    return True, ""


def validate_num_employees(num: Optional[int]) -> Tuple[bool, str]:
    """
    Validate number of employees (must be positive).
    
    Args:
        num: Number of employees to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if num is None:
        return True, ""  # Number of employees is optional
    
    if num < 0:
        return False, "Number of employees cannot be negative."
    
    if num > 10000000:  # Reasonable upper limit
        return False, "Number of employees seems too high (maximum 10 million)."
    
    return True, ""


def validate_region_fields(region_name: str, continent: str, currency: str) -> Tuple[bool, str]:
    """
    Validate region fields.
    
    Args:
        region_name: Region name
        continent: Continent name
        currency: Currency code/name
        
    Returns:
        (is_valid, error_message)
    """
    # Validate region name
    is_valid, error = validate_name(region_name, "Region name", min_length=1, max_length=100)
    if not is_valid:
        return False, error
    
    # Validate continent
    if not continent or not continent.strip():
        return False, "Continent is required."
    
    continent = continent.strip()
    if len(continent) > 100:
        return False, "Continent name is too long (maximum 100 characters)."
    
    # Validate currency
    if not currency or not currency.strip():
        return False, "Currency is required."
    
    currency = currency.strip()
    if len(currency) > 50:
        return False, "Currency is too long (maximum 50 characters)."
    
    return True, ""


def validate_game_id(game_id: Optional[int]) -> Tuple[bool, str]:
    """
    Validate game ID (must be positive).
    
    Args:
        game_id: Game ID to validate
        
    Returns:
        (is_valid, error_message)
    """
    if game_id is None:
        return False, "Game ID is required."
    
    if game_id <= 0:
        return False, "Game ID must be a positive integer."
    
    return True, ""


def validate_platform_id(platform_id: Optional[int]) -> Tuple[bool, str]:
    """
    Validate platform ID (must be positive if provided).
    
    Args:
        platform_id: Platform ID to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if platform_id is None:
        return True, ""  # Platform ID is optional
    
    if platform_id <= 0:
        return False, "Platform ID must be a positive integer."
    
    return True, ""


def validate_publisher_id(publisher_id: Optional[int]) -> Tuple[bool, str]:
    """
    Validate publisher ID (must be positive if provided).
    
    Args:
        publisher_id: Publisher ID to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if publisher_id is None:
        return True, ""  # Publisher ID is optional
    
    if publisher_id <= 0:
        return False, "Publisher ID must be a positive integer."
    
    return True, ""


def validate_manufacturer_id(manufacturer_id: Optional[int]) -> Tuple[bool, str]:
    """
    Validate manufacturer ID (must be positive if provided).
    
    Args:
        manufacturer_id: Manufacturer ID to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if manufacturer_id is None:
        return True, ""  # Manufacturer ID is optional
    
    if manufacturer_id <= 0:
        return False, "Manufacturer ID must be a positive integer."
    
    return True, ""


def validate_region_id(region_id: Optional[int]) -> Tuple[bool, str]:
    """
    Validate region ID (must be positive if provided).
    
    Args:
        region_id: Region ID to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if region_id is None:
        return True, ""  # Region ID is optional
    
    if region_id <= 0:
        return False, "Region ID must be a positive integer."
    
    return True, ""


def validate_generation(generation: Optional[int]) -> Tuple[bool, str]:
    """
    Validate platform generation.
    
    Args:
        generation: Generation number to validate (can be None)
        
    Returns:
        (is_valid, error_message)
    """
    if generation is None:
        return True, ""  # Generation is optional
    
    if generation < 1 or generation > 20:
        return False, "Generation must be between 1 and 20."
    
    return True, ""

