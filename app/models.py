from .extensions import db  

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100))
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(100))

class ComputerPart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    brand = db.Column(db.String(100))
    price = db.Column(db.Float)
    description = db.Column(db.String(200))
    image_url = db.Column(db.String(500))

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)