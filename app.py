from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy
from models import db, Card
import json, os

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(basedir, "tcg.db")
db.init_app(app)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/card/<int:card_id>")
def view_card(card_id):
    card = Card.query.filter_by(id=card_id)
    render_template(jsonify(card))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, host="0.0.0.0")