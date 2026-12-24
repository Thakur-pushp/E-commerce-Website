from flask import Blueprint, render_template
from database import *

buy_bp = Blueprint('buy',__name__)

@buy_bp.route('/ <int:product_id>', methods=['GET', 'POST'])
def buy(product_id):
    return render_template('buy.html')