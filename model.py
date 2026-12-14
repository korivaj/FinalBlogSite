from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin
from flask_login import UserMixin

db = SQLAlchemy()

admin = Admin()


class Blogs(db.Model):
    BlogID = db.Column(db.Integer, primary_key=True)
    Title = db.Column(db.String(80),nullable=False)
    Content = db.Column(db.Text, nullable=False)
    TimeStamp = db.Column(db.DateTime)
    Poster = db.Column(db.Integer, db.ForeignKey('users.UserID'), nullable=False)
    Comments = db.relationship("Comments", backref="blog",lazy=True)
    Edited = db.Column(db.Boolean)

class Comments(db.Model):
    CommentID = db.Column(db.Integer, primary_key=True)
    Content = db.Column(db.Text, nullable=False)
    TimeStamp = db.Column(db.DateTime)
    Poster = db.Column(db.Integer, db.ForeignKey('users.UserID'), nullable=False)
    Blog = db.Column(db.Integer, db.ForeignKey('blogs.BlogID'), nullable=False)
    Edited = db.Column(db.Boolean)

class Users(db.Model, UserMixin):
    UserID = db.Column(db.Integer, primary_key=True)
    id = db.Column(db.String(80), unique=True,nullable=False)
    Password = db.Column(db.String(256),nullable=False)