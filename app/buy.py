from flask import Blueprint, render_template,session,url_for,flash,redirect
from database import *

buy_bp = Blueprint('buy',__name__)

@buy_bp.route('/ <int:product_id>', methods=['GET', 'POST'])
def buy(product_id):
    connect = get_connection()
    display = connect.execute("SELECT * FROM product WHERE id = ?",(product_id,)).fetchall()
    connect.close()

    for i in display:
        j = dict(i)

    name = j['name']
    image = j['image']
    price = j['price']

    if "user_id" not in session:
        flash("Kindly please Login to continue")
        return redirect(url_for("auth.login"))

    username = session['username']

    return render_template('buy.html', name=name, image=image, price=price, username=username, product_id=product_id)