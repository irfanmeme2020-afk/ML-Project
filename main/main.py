from flask import Blueprint, jsonify, render_template, redirect, url_for, request, flash
from flask_login import current_user, login_required
from models import *


main_bp = Blueprint("main", __name__, template_folder="templates")

@main_bp.route("/")
@login_required
def index():
    return render_template("index.html")

@main_bp.route("/card/<int:card_id>")
def view_card(card_id):
    card = Card.query.get_or_404(card_id)
    return card.name

@main_bp.route("/get_card_details", methods=["POST"])
def get_card_details():
    data = request.json
    card_class = data.get("className")

    card = Card.query.filter_by(class_id=card_class).first()
    card_info = card.make_json() if card else None

    if card_info:
        return jsonify({"success": True, "card": card_info})
    return jsonify({"success": False, "error": "Card not found"}), 404

@main_bp.route("/add_to_collection", methods=["POST"])
def add_to_collection():
    data = request.json
    #If you've implemented User Login system, Uncomment the first line, then comment out the second line.
    user_id = current_user.id
    # user_id = 1 # Placeholder for testing 
    card_name = data.get("card_name")

    user = User.query.get(user_id)
    card = Card.query.filter_by(name=card_name).first()

    if not user or not card:
        return jsonify({"success": False, "error": "User or card not found"}), 404

    # Check if the user already has this card in their collection
    existing_entry = Collection.query.filter_by(user_id=user_id, card_id=card.id).first()
    if existing_entry:
        existing_entry.quantity += 1
    else:
        new_entry = Collection(user_id=user_id, card_id=card.id)
        db.session.add(new_entry)

    db.session.commit()
    return jsonify({"success": True, "message": "Card added to collection"})

@main_bp.route("/collection/<int:user_id>", methods=["GET"])
def view_collection(user_id):
    c = Collection.query.filter_by(user_id=user_id).all()
    return render_template("collection.html", collection = c)