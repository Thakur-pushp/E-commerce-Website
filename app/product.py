from flask import Blueprint, render_template
from database import *
import random

product_bp = Blueprint("product",__name__)

@product_bp.route("/, <int:product_id>", methods=['GET','POST'])
def product(product_id):
    connect = get_connection()
    details = connect.execute("SELECT * FROM product WHERE id = ?",(product_id,)).fetchall()
    connect.close()
    for i in details:
        j = dict(i)

    name = j['name']
    image = j['image']
    description  = j['description']
    price = j['price']
    discount = random.randint(50, 90)
    return render_template("product.html",name=name,image=image,description=description,price=price,discount=discount,product_id=product_id)