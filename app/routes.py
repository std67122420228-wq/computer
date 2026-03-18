from flask import render_template, request, redirect, url_for, session, flash
from flask_login import login_required
from .extensions import db
from .models import ComputerPart, User
from functools import wraps

def init_routes(app):

    def login_required(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login'))
            return f(*args, **kwargs)
        return decorated_function

    
    @app.route('/')
    def home():
     parts = ComputerPart.query.all() 
     return render_template('home.html', parts=parts)

 
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            confirm_password = request.form.get('confirm_password')

           
            if password != confirm_password:
                flash("รหัสผ่านไม่ตรงกัน!", "danger")
                return redirect(url_for('register'))

           
            user_exists = User.query.filter((User.username == username) | (User.email == email)).first()
            if user_exists:
                flash("ชื่อผู้ใช้หรืออีเมลนี้มีในระบบแล้ว", "danger")
                return redirect(url_for('register'))

           
            new_user = User(username=username, email=email, password=password)
            db.session.add(new_user)
            db.session.commit()
            flash("สมัครสมาชิกสำเร็จ!", "success")
            return redirect(url_for('login'))
            
        return render_template('register.html')

   
    @app.route('/login', methods=['GET', 'POST'])
    def login():
     if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username, password=password).first()
        
        if user:
            session['user_id'] = user.id
            session['username'] = user.username
            return redirect(url_for('home'))
        else:
           
            flash("ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง", "danger")
            return redirect(url_for('login')) 
            
     return render_template('login.html')
   
    @app.route('/logout')
    def logout():
        session.clear()
        return redirect(url_for('home'))

   
    @app.route('/add', methods=['GET', 'POST'])
    @login_required
    def add_part():
     if request.method == 'POST':
        new_part = ComputerPart(
            name=request.form.get('name'),
            brand=request.form.get('brand'),
            price=float(request.form.get('price')),
            description=request.form.get('description'),
            image_url=request.form.get('image_url'),
            user_id=session['user_id'] 
        )
        db.session.add(new_part)
        db.session.commit()
        return redirect(url_for('home'))
     return render_template('add.html')

    
    @app.route('/list')
    @login_required
    def list_parts():
        parts = ComputerPart.query.all()
        return render_template('list.html', parts=parts)

   
    @app.route('/change_password', methods=['GET', 'POST'])
    @login_required
    def change_password():
        if request.method == 'POST':
            user = User.query.get(session['user_id'])
            user.password = request.form['password']
            db.session.commit()
            return redirect(url_for('home'))
        return render_template('change_password.html')

   
    @app.route('/delete/<int:id>')
    @login_required
    def delete_part(id):
        part = ComputerPart.query.get(id)
        if part:
            db.session.delete(part)
            db.session.commit()
        return redirect(url_for('list_parts'))
    @app.route('/edit/<int:id>', methods=['GET', 'POST'])
    @login_required
    def edit_part(id):
        part = ComputerPart.query.get_or_404(id)
        if request.method == 'POST':
            part.name = request.form.get('name')
            part.brand = request.form.get('brand')
            part.price = float(request.form.get('price'))
            part.description = request.form.get('description')
            part.image_url = request.form.get('image_url')
            db.session.commit()
            flash("แก้ไขข้อมูลสำเร็จ!", "success")
            return redirect(url_for('list_parts'))
        return render_template('edit.html', part=part)
    @app.route('/search')
    def search():
     query = request.args.get('q', '')
     if query:
        
        parts = ComputerPart.query.filter(ComputerPart.name.ilike(f'%{query}%')).all()
     else:
        parts = ComputerPart.query.all()   
     return render_template('home.html', parts=parts, search_query=query)