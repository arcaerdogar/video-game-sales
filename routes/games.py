from flask import Blueprint, render_template, request, redirect, flash, url_for
from repositories.game_repo import get_all_games, get_game_by_id, get_all_games_with_details, get_game_with_details_by_id, get_games_count, get_distinct_genres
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
    
    # Get filter parameters
    platform_id = request.args.get('platform_id', type=int)
    genre = request.args.get('genre', type=str)
    publisher_id = request.args.get('publisher_id', type=int)
    search = request.args.get('search', type=str)
    
    # Get sort parameters
    sort_by = request.args.get('sort_by', 'game_id', type=str)
    sort_order = request.args.get('sort_order', 'ASC', type=str)
    
    # Get counts with filters
    total_count = get_games_count(platform_id=platform_id, genre=genre, publisher_id=publisher_id, search=search)
    total_pages = math.ceil(total_count / ITEMS_PER_PAGE) if total_count > 0 else 1
    offset = (page - 1) * ITEMS_PER_PAGE
    
    # Get games with filters and sorting
    games = get_all_games_with_details(
        limit=ITEMS_PER_PAGE,
        offset=offset,
        platform_id=platform_id,
        genre=genre,
        publisher_id=publisher_id,
        search=search,
        sort_by=sort_by,
        sort_order=sort_order
    )
    
    # Get filter options
    platforms = get_all_platforms(limit=1000, offset=0)
    publishers = get_all_publishers(limit=1000, offset=0)
    genres = get_distinct_genres()
    
    return render_template(
        "games/games_list.html",
        games=games,
        active_page="games",
        current_page=page,
        total_pages=total_pages,
        total_count=total_count,
        platforms=platforms,
        publishers=publishers,
        genres=genres,
        current_filters={
            'platform_id': platform_id,
            'genre': genre,
            'publisher_id': publisher_id,
            'search': search,
            'sort_by': sort_by,
            'sort_order': sort_order
        }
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
