from models import *
from app import app
from flask import render_template, redirect
from forms import *
from ext import db
from os import path
from flask_login import login_user, logout_user, login_required, current_user



@app.route('/')
def home():
    posts = Post.query.all()
    return render_template('home.html', posts=posts)


@app.route('/notifications')
def notifications():
    return render_template('notifications.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/savedprograms')
def savedprograms():
    return render_template('savedprograms.html')

@app.route('/createpost', methods=["GET", "POST"])
def createpost():
    form = PostForm()
    if form.validate_on_submit():
        new_post = Post(
            content=form.content.data)
        image = form.image.data
        directory = path.join(app.root_path, 'static', 'uploads', image.filename)
        image.save(directory)
        new_post.image = image.filename
        db.session.add(new_post)
        db.session.commit()
        return redirect ('/profile')
    return render_template('createpost.html', form=form)

@app.route('/login', methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user:
            login_user(user)
            return redirect ('/')
    return render_template('login.html', form=form)

@app.route('/logout')
def logout():
    logout_user()
    return redirect('/')

@app.route('/editprofile', methods=["GET", "POST"])
def editprofile():
    return render_template('editprofile.html')


@app.route('/register', methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        username = form.username.data
        password = form.password.data
        email = form.email.data
        new_user = User(username=username, password=password, email=email)
        db.session.add(new_user)
        db.session.commit()
        return redirect ('/')
    return render_template('register.html', form=form)


@app.route("/delete_post/<int:post_id>")
def delete_post(post_id):
    post = Post.query.get(post_id)
    if post:
        db.session.delete(post)
        db.session.commit()
    return redirect("/")