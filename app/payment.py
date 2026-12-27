from flask import Blueprint, render_template, request
from database import *


payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/', methods=['POST','GET'])
def payment():
    name = request.form["fullname"].strip()
    address = request.form.get('address','').strip()
    city = request.form.get('city','').strip()
    state = request.form.get('state','').strip()
    mobile = request.form.get('mobile','').strip()
    product_id = request.form.get("product_id","").strip()
    mode = request.form.get('payment-mode',"").strip()

    full_address = address+" "+city+" "+state

    connect = get_connection()
    connect.execute("""
        INSERT INTO payment (user_name, product_id, address, mobile,mode)
        VALUES (?,?,?,?,?)
    """,(name,product_id,full_address,mobile, mode))
    connect.commit()
    connect.close()
    
    return render_template('payment.html')