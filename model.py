from flask import Flask

from flask_sqlalchemy import SQLAlchemy

page=Flask(__name__)

page.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///Sudhagar.db"
page.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

db=SQLAlchemy(page)

class Library(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(45))
    author=db.Column(db.String(50))
    published_year=db.Column(db.Integer)
    gender=db.Column(db.String(10))
    

 
