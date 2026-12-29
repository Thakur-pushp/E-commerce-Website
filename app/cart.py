from flask import Blueprint,session,redirect,url_for,render_template,flash, abort
from database import *
import json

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

@cart_bp.route("/view_cart", methods=['GET'])
def view_cart():
    session_user_id = session.get('user_id')
    if session_user_id is None:
        flash("Kindly please Login to continue")
        return redirect(url_for("auth.login"))
         
    connect = get_connection()
    try:
        display = connect.execute("SELECT product_id FROM cart WHERE user_id = ?",(session_user_id,),).fetchall()
    finally:
        connect.close()

    items = [dict(i) for i in display]
    product_ids = [item['product_id'] for item in items]

    connect = get_connection()
    rows = connect.execute(
        "SELECT * FROM product WHERE id IN (SELECT value FROM json_each(?))",
        (json.dumps(product_ids),)
    ).fetchall()
    connect.close()

    return render_template('cart.html', rows=rows)

@cart_bp.route("/remove/<int:product_id>")
def remove(product_id):
     user_id = session.get('user_id')

     if user_id in None:
          abort(401)

     connect = get_connection()
     connect.execute("DELETE FROM cart WHERE product_id = ? AND user_id = ?",(product_id, user_id))
     connect.commit()
     connect.close()

     return redirect(url_for('cart.view_cart'))