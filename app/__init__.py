from flask import Flask
from dotenv import load_dotenv
import os

from .extensions import db  

def create_app():
    load_dotenv()

    app = Flask(__name__)
    app.secret_key = 'nonlaphon_secret_key'

    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("DATABASE_URL")
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    
    from .routes import init_routes
    init_routes(app)

    return app