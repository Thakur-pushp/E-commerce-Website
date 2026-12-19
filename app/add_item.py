from flask import Blueprint, render_template

add_item_bp = Blueprint("add_item", __name__)

@add_item_bp.route("/")
def add_item():
    return render_template("add_item.html")