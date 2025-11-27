from flask import url_for

from repositories.game_repo import (
    create_game,
    update_game,
    delete_game,
    duplicate_game,
    get_game_by_id
)
from repositories.sales_repo import create_sales, get_sales_by_game_id, update_sales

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

            # Convert to int if provided, otherwise None
            platform_id = int(platform_id) if platform_id else None
            publisher_id = int(publisher_id) if publisher_id else None
            release_year = int(release_year) if release_year else None

            new_id = create_game(title, genre, release_year, platform_id, publisher_id)

            # Handle sales data if provided
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")

            # Convert sales to float if provided
            na_sales = float(na_sales) if na_sales else None
            eu_sales = float(eu_sales) if eu_sales else None
            jp_sales = float(jp_sales) if jp_sales else None
            other_sales = float(other_sales) if other_sales else None

            # Calculate global_sales if any sales data exists
            global_sales = None
            if na_sales is not None or eu_sales is not None or jp_sales is not None or other_sales is not None:
                global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
                if global_sales > 0:
                    create_sales(
                        new_id,
                        na_sales,
                        eu_sales,
                        jp_sales,
                        other_sales,
                        global_sales
                    )

            return {
                "status": "success",
                "message": f"Game '{title}' created.",
                "redirect": url_for("games.games_show", id=new_id)
            }

        case "UPDATE":
            title = form.get("title")
            genre = form.get("genre")
            release_year = form.get("release_year")
            platform_id = form.get("platform_id")
            publisher_id = form.get("publisher_id")

            # Convert to int if provided, otherwise None
            platform_id = int(platform_id) if platform_id else None
            publisher_id = int(publisher_id) if publisher_id else None
            release_year = int(release_year) if release_year else None
            game_id = int(game_id) if game_id else None

            update_game(
                game_id,
                title,
                genre,
                release_year,
                platform_id,
                publisher_id
            )

            # Handle sales data if provided
            na_sales = form.get("na_sales")
            eu_sales = form.get("eu_sales")
            jp_sales = form.get("jp_sales")
            other_sales = form.get("other_sales")

            # Convert sales to float if provided
            na_sales = float(na_sales) if na_sales else None
            eu_sales = float(eu_sales) if eu_sales else None
            jp_sales = float(jp_sales) if jp_sales else None
            other_sales = float(other_sales) if other_sales else None

            # Calculate global_sales if any sales data exists
            if na_sales is not None or eu_sales is not None or jp_sales is not None or other_sales is not None:
                global_sales = (na_sales or 0) + (eu_sales or 0) + (jp_sales or 0) + (other_sales or 0)
                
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
                elif global_sales > 0:
                    # Create new sales record if global_sales > 0
                    create_sales(
                        game_id,
                        na_sales,
                        eu_sales,
                        jp_sales,
                        other_sales,
                        global_sales
                    )

            return {
                "status": "success",
                "message": "Game updated successfully.",
                "redirect": url_for("games.games_show", id=game_id)
            }

        case "DELETE":
            game_id = int(game_id) if game_id else None
            delete_game(game_id)

            return {
                "status": "success",
                "message": "Game deleted.",
                "redirect": url_for("games.games_index")
            }

        case "DUPLICATE":
            game_id = int(game_id) if game_id else None
            new_id = duplicate_game(game_id)

            return {
                "status": "success",
                "message": "Game duplicated.",
                "redirect": url_for("games.games_show", id=new_id)
            }

        case _:
            return {
                "status": "error",
                "message": f"Unknown action: {action}",
                "redirect": url_for("games.games_index")
            }
