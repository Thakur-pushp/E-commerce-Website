from flask import Blueprint,session,redirect,url_for,render_template,flash
from database import *

cart_bp = Blueprint('cart',__name__)

@cart_bp.route('/<int:product_id>')
def add_cart(product_id):
    if "user_id" not in session:
            flash("Kindly please Login to continue")
            return redirect(url_for("auth.login"))

    connect = get_connection()
    connect.execute("""
        INSERT INTO cart (product_id, user_id)
        VALUES (?,?)
    """,(product_id, session['user_id']))
    connect.commit()
    connect.close()
    print(f"{product_id} added successfull to {session['user_id']} cart")
    
    return "",204

@cart_bp.route("/view_cart/<string:user_id>")
def view_cart(user_id):

    if "user_id" not in session:
        flash("Kindly please Login to continue")
        return redirect(url_for("auth.login"))
         
    connect = get_connection()
    display = connect.execute("SELECT product_id FROM cart WHERE user_id = ?",(user_id,),).fetchall()
    connect.close()

    items = [dict(i) for i in display]
    product_ids = set([item['product_id'] for item in items])

    return f'{product_ids}',200