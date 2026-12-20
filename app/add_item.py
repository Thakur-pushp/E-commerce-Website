import os
from flask import Blueprint, render_template, request, redirect, url_for,current_app
from database import *
from werkzeug.utils import secure_filename

add_item_bp = Blueprint("add_item", __name__)

@add_item_bp.route("/")
def add_item():
    return render_template("add_item.html")

@add_item_bp.route("/product", methods=['GET','POST'])
def add_product():
    name = request.form['name'].strip()
    description = request.form["description"].strip()
    price = request.form["price"].strip()
    image = request.files.get("image")

    if image and image.filename:
        filename = secure_filename(image.filename)
        upload_folder = os.path.join(current_app.static_folder,"images")
        os.makedirs(upload_folder, exist_ok=True)
        image.save(os.path.join(upload_folder, filename))

    connect = get_connection()
    connect.execute("""
        INSERT INTO product(name, description, price, image)
        VALUES(?,?,?,?)
    """,(name,description,price,filename))
    connect.commit()
    display = connect.execute("SELECT * FROM product").fetchall()
    connect.close()
    for i in display:
        print(dict(i))
    return (redirect(url_for('admin.admin')))