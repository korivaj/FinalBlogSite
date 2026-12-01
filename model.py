from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

db = SQLAlchemy()

admin = Admin()


class Blogs(db.Model):
    BlogID = db.Column(db.Integer, primary_key=True)
    Content = db.Column(db.Text, nullable=False)
    TimeStamp = db.Column(db.DateTime)
    Poster = db.Column(db.Integer, db.ForeignKey('users.UserID'), nullable=False)
    Comments = db.relationship("Comments", backref="blog",lazy=True)
    

class Comments(db.Model):
    CommentID = db.Column(db.Integer, primary_key=True)
    Content = db.Column(db.Text, nullable=False)
    TimeStamp = db.Column(db.DateTime)
    Poster = db.Column(db.Integer, db.ForeignKey('users.UserID'), nullable=False)
    Blog = db.Column(db.Integer, db.ForeignKey('blogs.BlogID'), nullable=False)

class Users(db.Model):
    UserID = db.Column(db.Integer, primary_key=True)
    Username = db.Column(db.String(32),nullable=False)
    Password = db.Column(db.String(32),nullable=False)
    Discription = db.Column(db.Text,nullable=False)
