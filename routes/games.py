from flask import Blueprint, render_template, request, redirect, flash, url_for
from repositories.game_repo import get_all_games, get_game_by_id, get_all_games_with_details, get_game_with_details_by_id, get_games_count
from repositories.platform_repo import get_all_platforms
from repositories.publishers_repo import get_all_publishers
from actions.games import handle_game_action
import math

games_bp = Blueprint("games", __name__)

ITEMS_PER_PAGE = 50


@games_bp.route("/games", methods=["GET"])
def games_index():
    page = request.args.get('page', 1, type=int)
    if page < 1:
        page = 1
    
    total_count = get_games_count()
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE)
    offset = (page - 1) * ITEMS_PER_PAGE
    
    games = get_all_games_with_details(limit=ITEMS_PER_PAGE, offset=offset)
    
    return render_template(
        "games/games_list.html",
        games=games,
        active_page="games",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count
    )


@games_bp.route("/games/<int:id>", methods=["GET"])
def games_show(id):
    game = get_game_with_details_by_id(id)

    if game is None:
        flash("Game not found.", "error")
        return redirect(url_for("games.games_index"))

    return render_template("games/game_detail.html", game=game, active_page="games")


@games_bp.route("/games/new", methods=["GET"])
def games_new():
    platforms = get_all_platforms(limit=1000, offset=0)
    publishers = get_all_publishers(limit=1000, offset=0)
    
    return render_template(
        "games/game_form.html",
        platforms=platforms,
        publishers=publishers,
        active_page="games"
    )


@games_bp.route("/games/<int:id>/edit", methods=["GET"])
def games_edit(id):
    game = get_game_with_details_by_id(id)
    
    if game is None:
        flash("Game not found.", "error")
        return redirect(url_for("games.games_index"))
    
    platforms = get_all_platforms(limit=1000, offset=0)
    publishers = get_all_publishers(limit=1000, offset=0)
    
    return render_template(
        "games/game_edit.html",
        game=game,
        platforms=platforms,
        publishers=publishers,
        active_page="games"
    )


@games_bp.route("/games/action", methods=["POST"])
def games_action_handler():
    result = handle_game_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])
