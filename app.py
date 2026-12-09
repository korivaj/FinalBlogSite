from flask import Flask, render_template, render_template_string, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from model import db ,admin, Blogs, Comments, Users
from flask_admin.contrib.sqla import ModelView
import flask_login
from werkzeug.security import check_password_hash, generate_password_hash
from dotenv import load_dotenv
from datetime import datetime
import os

# Create our Flask app object
app = Flask(__name__)
login_manager = flask_login.LoginManager()

# Configure the flask app instance
CONFIG_TYPE = os.getenv('CONFIG_TYPE', default='config.DevelopmentConfig')
app.config.from_object(CONFIG_TYPE)
app.config["REMEMBER_COOKIE_SAMESITE"] = "strict"
app.config["SESSION_COOKIE_SAMESITE"] = "strict"

# Create an instance of SQLAlchemy as our db object
db.init_app(app)
login_manager.init_app(app)

admin.init_app(app)
admin.add_view(ModelView(Blogs, db.session, category="Posts"))
admin.add_view(ModelView(Comments, db.session, category="Comments"))
admin.add_view(ModelView(Users, db.session, category="Users"))


# Placeholder Loging test

@login_manager.user_loader
def user_loader(id):
    return Users.query.filter_by(id = id).first()

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        user = Users.query.filter_by(id = request.form["uname"]).first()
        password = request.form["password"]
        if user is None or not check_password_hash(user.Password,password):
            return redirect(url_for("login"))        
        flask_login.login_user(user)
        return redirect("/")
    return """<form method=post>
          Username: <input name="uname"><br>
          Password: <input name="password" type=password><br>
          <button>Log In</button>
        </form>"""

@app.route("/loginRequired")
@login_manager.unauthorized_handler
def loginRequired():
    return render_template("loginRequired.html")


@app.route("/protected")
@flask_login.login_required
def protected():
    return render_template_string(
        "Logged in as: {{ user.id }}",
        user=flask_login.current_user
    )

@app.route("/logout")
def logout():
    flask_login.logout_user()
    return redirect("/")


@app.route("/regester", methods=['GET', 'POST'])
def regester():
    if request.method == "POST":
        uname = request.form["uname"]
        password = generate_password_hash(request.form["password"])
        newUser = Users(
            id = uname, # type: ignore
            Password = password, # type: ignore
        )
        db.session.add(newUser)
        db.session.commit()
        
        flask_login.login_user(newUser)
        return redirect("/")
        
    return """<form method=post>
          Username: <input name="uname"><br>
          Password: <input name="password" type=password><br>
          <button>Regester</button>
        </form>"""


@app.context_processor
def userContext():
    try:
        return dict(
            user = flask_login.current_user.id
        )
    except AttributeError:
        return dict()



# ==========================
# ROUTES
# ==========================

# Home page view


@app.route('/')
def index():
    try:   
        return render_template('index.html')
    except AttributeError:
        return render_template('index.html')
    



@app.route('/blog/view')
def viewBlogs():
    blogs = Blogs.query.all()

    return render_template('viewBlogs.html', blogs=blogs)


@app.route('/blog/view/<int:id>', methods=['GET', 'POST'])
def viewBlog(id):
    if request.method == "POST":
        newComment = Comments(
            Content = request.form["Comment"],  # type: ignore
            TimeStamp = datetime.now(), # type: ignore
            Poster = flask_login.current_user.id, # type: ignore
            Blog = id # type: ignore
        )
        db.session.add(newComment)
        db.session.commit()
        return redirect(request.url)
    
    blog = Blogs.query.filter_by(BlogID = id).first()
    comments = Comments.query.filter_by(Blog = id).all()
    return render_template('viewBlogID.html',blog = blog, comments = comments)


@app.route('/newPost', methods=['GET', 'POST'])
@flask_login.login_required
def newPost():
    if request.method == 'POST':
        newPost = Blogs(
            Title = request.form['Title'], # type: ignore
            Content = request.form['Content'], # type: ignore
            Poster = flask_login.current_user.id, # type: ignore
            TimeStamp = datetime.now() # type: ignore
        )
        db.session.add(newPost)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('newPost.html')
'''

@app.route('/members/add', methods=['GET', 'POST'])
def add_member():
    bands = Bands.query.all()  # Students see querying with relationships
    if request.method == 'POST':
        new_member = Members(
            MemberName=request.form.get('membername'),  # type: ignore
            MainPosition=request.form.get('mainposition')  # type: ignore
            # BandID=request.form['bandid']  # type: ignore
        )
        db.session.add(new_member)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_member.html', bands=bands)



@app.route('/memberships/edit/<int:id>', methods=['GET', 'POST'])
def edit_membership(membership_id):
    membership = Memberships.query.get_or_404(membership_id)
    bands = Bands.query.all()
    members = Members.query.all()
    if request.method == 'POST':
        membership.MembershipID = request.form.get('membership_id')
        membership.BandID = request.form.get('bandid')
        membership.MemberID = request.form.get('memberid')
        membership.Role = request.form.get('role')
        membership.StartYear = request.form.get('startyear') or None
        membership.EndYear = request.form.get('endyear') or None
        db.session.commit()
        # flash('Membership updated', 'success')
        return redirect(url_for('view_by_band'))
    return render_template('edit_membership.html', membership=membership, bands=bands,
    members=members)


@app.route('/memberships/delete/<int:id>')
def delete_membership(id):
    membership = Memberships.query.get_or_404(id)
    db.session.delete(membership)
    db.session.commit()
    # flash('Membership removed', 'success')
    return redirect(url_for('view_by_band'))

'''

# Create DB and tables if they don't exist
with app.app_context():
    db.create_all()

# Run the app if this file is launched via Python (instead of flask run --debug)
if __name__ == '__main__':
    app.run(debug=True)
