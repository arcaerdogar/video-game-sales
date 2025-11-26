from flask import Blueprint, render_template, request, redirect, flash, url_for
from repositories.game_repo import get_all_games, get_game_by_id, get_all_games_with_details, get_game_with_details_by_id
from actions.games import handle_game_action

games_bp = Blueprint("games", __name__)


@games_bp.route("/games", methods=["GET"])
def games_index():
    games = get_all_games_with_details()
    return render_template("games/games_list.html", games=games, active_page="games")


@games_bp.route("/games/<int:id>", methods=["GET"])
def games_show(id):
    game = get_game_with_details_by_id(id)

    if game is None:
        flash("Game not found.", "error")
        return redirect(url_for("games.games_index"))

    return render_template("games/game_detail.html", game=game, active_page="games")


@games_bp.route("/games/action", methods=["POST"])
def games_action_handler():
    result = handle_game_action(request.form)
    flash(result["message"], result["status"])
    return redirect(result["redirect"])
