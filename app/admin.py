from flask import Blueprint,render_template
from database import *

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
def admin():
    connect = get_connection()
    rows = connect.execute("SELECT p.id, p.user_name, p.product_id, p.address, p.mobile, p.mode, pr.price FROM payment AS p LEFT JOIN product AS pr ON p.product_id = pr.id ORDER BY p.id DESC").fetchall()
    order_count = connect.execute("SELECT COUNT(*) FROM payment").fetchone()[0]
    user_count = connect.execute("SELECT COUNT(*) FROM user").fetchone()[0]
    total_revenue = connect.execute("SELECT COALESCE(SUM(pr.price), 0) FROM payment AS p LEFT JOIN product AS pr ON p.product_id = pr.id").fetchone()[0]
    connect.close()
    return render_template('admin.html',rows=rows,order_count=order_count, user_count=user_count,total_revenue=total_revenue)