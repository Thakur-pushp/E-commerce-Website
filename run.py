from flask import Flask, render_template
from database import *
from app.authentication.auth import *
from app.admin import admin_bp
from app.add_item import add_item_bp
from app.product import product_bp
from app.buy import buy_bp
from app.cart import cart_bp
from app.payment import payment_bp
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("App_Secret_Key")
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(admin_bp, url_prefix="/admin")
app.register_blueprint(add_item_bp, url_prefix="/add_item")
app.register_blueprint(product_bp, url_prefix="/product_details")
app.register_blueprint(buy_bp, url_prefix="/buy")
app.register_blueprint(cart_bp, url_prefix="/cart")
app.register_blueprint(payment_bp, url_prefix='/payment')

@app.route('/')
def home():
    connect = get_connection()
    products = connect.execute("SELECT * FROM product").fetchall()
    connect.close()
    return render_template('home.html',products=products)


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)