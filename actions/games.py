from flask import url_for

from repositories.game_repo import (
    create_game,
    update_game,
    delete_game,
    duplicate_game,
    get_game_by_id
)

def handle_game_action(form):
    action = form.get("action")
    game_id = form.get("id")

    match action:
        case "CREATE":
            title = form.get("title")
            genre = form.get("genre")
            release_year = form.get("release_year")

            new_id = create_game(title, genre, release_year)

            return {
                "status": "success",
                "message": f"Game '{title}' created.",
                "redirect": url_for("games.games_show", id=new_id)
            }

        case "UPDATE":
            update_game(
                game_id,
                form.get("title"),
                form.get("genre"),
                form.get("release_year")
            )

            return {
                "status": "success",
                "message": "Game updated successfully.",
                "redirect": url_for("games.games_show", id=game_id)
            }

        case "DELETE":
            delete_game(game_id)

            return {
                "status": "success",
                "message": "Game deleted.",
                "redirect": url_for("games.games_index")
            }

        case "DUPLICATE":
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
