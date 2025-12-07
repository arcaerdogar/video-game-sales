from flask import Blueprint, render_template, request, redirect, flash, url_for

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["GET"])
def login():
    return "Login Page"

@auth_bp.route("/register", methods=["GET"])
def register():
    return "Register Page"