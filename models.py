from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    mana_cost = db.Column(db.String(50))
    cmc = db.Column(db.Integer)
    type_line = db.Column(db.String(100))
    oracle_text = db.Column(db.Text)
    power = db.Column(db.String(10))
    toughness = db.Column(db.String(10))
    class_id = db.Column(db.String(50), unique=True)

    def make_json(self):
        data = {
                "name" : self.name,
                "mana_cost" : self.mana_cost,
                "cmc" : self.cmc,
                "type_line" : self.type_line,
                "oracle_text" : self.oracle_text,
                "power" : self.power,
                "toughness" : self.toughness
        }
        return data



# === USER (Flask-Login) ===
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), nullable=False)
    firstname = db.Column(db.String(120), nullable=False)
    lastname = db.Column(db.String(120), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    profile_pic = db.Column(db.String(255), default="default_profile.png")
    is_admin = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<User {self.username}>"

class Collection(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    card_id = db.Column(db.Integer, db.ForeignKey("card.id"), nullable=False)
    quantity = db.Column(db.Integer, default=1)
    
    card = db.relationship("Card", backref="collections", lazy=True)
    user = db.relationship("User", backref="collections", lazy=True)

    