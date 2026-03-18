from app import create_app
from app.extensions import db
from app.models import ComputerPart

app = create_app()
app.secret_key = 'your_secret_key_here' 

with app.app_context():
    db.create_all() 

if __name__ == '__main__':
    app.run(debug=True)