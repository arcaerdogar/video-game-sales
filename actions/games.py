from flask import url_for

from config.db import get_db
from repositories.game_repo import (
    create_game,
    update_game,
    delete_game,
    duplicate_game,
    get_game_by_id
)
from repositories.sales_repo import create_sales, get_sales_by_game_id, update_sales
from utils.validation import (
    safe_int,
    safe_float,
    validate_game_title,
    validate_genre,
    validate_release_year,
    validate_sales_value,
    validate_platform_id,
    validate_publisher_id,
)

def handle_game_action(form):
    action = form.get("action")
    game_id = form.get("id")

    match action:
        case "CREATE":
            title = form.get("title")
            genre = form.get("genre")
            release_year = form.get("release_year")
            platform_id = form.get("platform_id")
            publisher_id = form.get("publisher_id")

            # Validate required fields
            is_valid, error_msg = validate_game_title(title)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            is_valid, error_msg = validate_genre(genre)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            # Convert to int if provided, otherwise None
            platform_id = safe_int(platform_id)
            publisher_id = safe_int(publisher_id)
            release_year = safe_int(release_year)

            # Validate IDs
            is_valid, error_msg = validate_platform_id(platform_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            is_valid, error_msg = validate_publisher_id(publisher_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            is_valid, error_msg = validate_release_year(release_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            # Handle sales data if provided
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")

            # Convert sales to float if provided
            na_sales = safe_float(na_sales)
            eu_sales = safe_float(eu_sales)
            jp_sales = safe_float(jp_sales)
            other_sales = safe_float(other_sales)

            # Validate sales values
            is_valid, error_msg = validate_sales_value(na_sales, "NA Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            is_valid, error_msg = validate_sales_value(eu_sales, "EU Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            is_valid, error_msg = validate_sales_value(jp_sales, "JP Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            is_valid, error_msg = validate_sales_value(other_sales, "Other Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_index")
                }

            # Calculate global_sales if any sales data exists
            global_sales = None
            if na_sales is not None or eu_sales is not None or jp_sales is not None or other_sales is not None:
                global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
                if global_sales <= 0:
                    global_sales = None

            # Transaction: Create game and sales atomically
            db = get_db()
            try:
                # Check if sales_id column exists in games table
                cursor = db.cursor()
                cursor.execute("""
                    SELECT column_name 
                    FROM information_schema.columns 
                    WHERE table_name = 'games' AND column_name = 'sales_id';
                """)
                has_sales_id = cursor.fetchone() is not None
                cursor.close()
                
                if has_sales_id:
                    # New schema: Create sales first, then game with sales_id
                    sales_id = create_sales(
                        None,  # game_id will be set after game is created
                        na_sales if na_sales is not None else 0.0,
                        eu_sales if eu_sales is not None else 0.0,
                        jp_sales if jp_sales is not None else 0.0,
                        other_sales if other_sales is not None else 0.0,
                        global_sales if global_sales is not None and global_sales > 0 else 0.0
                    )
                    
                    # Create game with sales_id
                    new_id = create_game(title, genre, release_year, platform_id, publisher_id, sales_id)
                    
                    # Update sales record with game_id
                    from repositories.sales_repo import update_sales
                    update_sales(sales_id, new_id, 
                        na_sales if na_sales is not None else 0.0,
                        eu_sales if eu_sales is not None else 0.0,
                        jp_sales if jp_sales is not None else 0.0,
                        other_sales if other_sales is not None else 0.0,
                        global_sales if global_sales is not None and global_sales > 0 else 0.0
                    )
                else:
                    # Old schema: Create game first, then sales
                    new_id = create_game(title, genre, release_year, platform_id, publisher_id)
                    
                    # Create sales record - every game must have exactly one sales record
                    create_sales(
                        new_id,
                        na_sales if na_sales is not None else 0.0,
                        eu_sales if eu_sales is not None else 0.0,
                        jp_sales if jp_sales is not None else 0.0,
                        other_sales if other_sales is not None else 0.0,
                        global_sales if global_sales is not None and global_sales > 0 else 0.0
                    )
                
                db.commit()
                
                return {
                    "status": "success",
                    "message": f"Game '{title}' created.",
                    "redirect": url_for("games.games_show", id=new_id)
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to create game: {str(e)}",
                    "redirect": url_for("games.games_index")
                }

        case "UPDATE":
            title = form.get("title")
            genre = form.get("genre")
            release_year = form.get("release_year")
            platform_id = form.get("platform_id")
            publisher_id = form.get("publisher_id")

            # Validate game_id
            game_id = safe_int(game_id)
            if not game_id or game_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid game ID.",
                    "redirect": url_for("games.games_index")
                }

            # Validate required fields
            is_valid, error_msg = validate_game_title(title)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            is_valid, error_msg = validate_genre(genre)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            # Convert to int if provided, otherwise None
            platform_id = safe_int(platform_id)
            publisher_id = safe_int(publisher_id)
            release_year = safe_int(release_year)

            # Validate IDs
            is_valid, error_msg = validate_platform_id(platform_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            is_valid, error_msg = validate_publisher_id(publisher_id)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            is_valid, error_msg = validate_release_year(release_year)
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            # Handle sales data if provided
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")

            # Convert sales to float if provided
            na_sales = safe_float(na_sales)
            eu_sales = safe_float(eu_sales)
            jp_sales = safe_float(jp_sales)
            other_sales = safe_float(other_sales)

            # Validate sales values
            is_valid, error_msg = validate_sales_value(na_sales, "NA Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            is_valid, error_msg = validate_sales_value(eu_sales, "EU Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            is_valid, error_msg = validate_sales_value(jp_sales, "JP Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            is_valid, error_msg = validate_sales_value(other_sales, "Other Sales")
            if not is_valid:
                return {
                    "status": "error",
                    "message": error_msg,
                    "redirect": url_for("games.games_show", id=game_id)
                }

            # Calculate global_sales if any sales data exists
            global_sales = None
            if na_sales is not None or eu_sales is not None or jp_sales is not None or other_sales is not None:
                global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
                if global_sales <= 0:
                    global_sales = None

            # Transaction: Update game and sales atomically
            db = get_db()
            try:
                update_game(
                    game_id,
                    title,
                    genre,
                    release_year,
                    platform_id,
                    publisher_id
                )

                # Handle sales update/create if sales data exists
                if global_sales is not None:
                    # Check if sales record exists for this game
                    existing_sales = get_sales_by_game_id(game_id)
                    
                    if existing_sales:
                        # Update existing sales record
                        update_sales(
                            existing_sales['sales_id'],
                            game_id,
                            na_sales,
                            eu_sales,
                            jp_sales,
                            other_sales,
                            global_sales
                        )
                    else:
                        # Create new sales record
                        create_sales(
                            game_id,
                            na_sales,
                            eu_sales,
                            jp_sales,
                            other_sales,
                            global_sales
                        )
                
                db.commit()
                
                return {
                    "status": "success",
                    "message": "Game updated successfully.",
                    "redirect": url_for("games.games_show", id=game_id)
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to update game: {str(e)}",
                    "redirect": url_for("games.games_show", id=game_id)
                }

        case "DELETE":
            game_id = safe_int(game_id)
            if not game_id or game_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid game ID.",
                    "redirect": url_for("games.games_index")
                }
            
            # Transaction: Delete game and related sales atomically
            db = get_db()
            try:
                delete_game(game_id)
                db.commit()
                
                return {
                    "status": "success",
                    "message": "Game deleted.",
                    "redirect": url_for("games.games_index")
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to delete game: {str(e)}",
                    "redirect": url_for("games.games_index")
                }

        case "DUPLICATE":
            game_id = safe_int(game_id)
            if not game_id or game_id <= 0:
                return {
                    "status": "error",
                    "message": "Invalid game ID.",
                    "redirect": url_for("games.games_index")
                }
            
            # Transaction: Duplicate game atomically
            db = get_db()
            try:
                new_id = duplicate_game(game_id)
                db.commit()
                
                return {
                    "status": "success",
                    "message": "Game duplicated.",
                    "redirect": url_for("games.games_show", id=new_id)
                }
            except Exception as e:
                db.rollback()
                return {
                    "status": "error",
                    "message": f"Failed to duplicate game: {str(e)}",
                    "redirect": url_for("games.games_index")
                }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("games.games_index")
            }
