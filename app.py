from flask import Flask,render_template,redirect,request

from model import *

@page.before_request
def create_data():
    db.create_all()

@page.route("/")
def home():
    return "ORM TASK Done!!!!!!!!!!!!"   

@page.route("/register",methods=["POST","GET"]) 
def create():
    if request.method=="POST":
        uid=request.form.get("id")
        title1=request.form.get("title")
        author1=request.form.get("author")
        pu_year=request.form.get("published_year")
        gender1=request.form.get("gender") 
        create=Library(id=uid,title=title1,author=author1,published_year=pu_year,gender=gender1)
        db.session.add(create)
        db.session.commit() 
        return "<h1> Data Added Successfull</h1>"      
    return render_template("login.html")

@page.route("/read")
def view():
    view=Library.query.all()
    return render_template("view.html",view=view)

@page.route("/update/<uid>",methods=["POST","GET"])
def update(uid):
    edi=Library.query.get(uid)
    if request.method=="POST":
        edi.id=request.form.get("id")
        edi.title=request.form.get("title")
        edi.author=request.form.get("author")
        edi.published_year=request.form.get("published_year")
        edi.gender=request.form.get("gender")
        db.session.commit()
        return redirect("/read")
    return render_template("update.html",edit=edi)

@page.route("/delete/<uid>",methods=["POST","GET"])
def drop(uid):
    dro=Library.query.get(uid)
    if request.method=="POST":
        db.session.delete(dro)
        db.session.commit()
        return redirect("/read")

    return render_template("delete.html",drop=dro)
    

if __name__ == "__main__":
    page.run(debug=True)



   