from flask import (render_template, request, session,
                   redirect, url_for, flash, Blueprint, make_response)
from eshopper.products.modules import product
from eshopper.user.modules import user_login
from eshopper.cart1.modules import Cart
from eshopper.purchase.modules import purchase, temp_purchase, payment_details
from eshopper import app, db, bcrypt, params
import pdfkit

discount = Blueprint('discount', __name__)


# for individual item
@discount.route("/discount", methods=['GET', 'POST'])
def add_discount():
    product2 = product.query.all()
    for product1 in product2:
        if product1.productprice < 500:
            product1.discount = 0.0
        elif product1.productprice < 1000:
            product1.discount = product1.productprice * 5 / 100
        elif product1.productprice < 10000:
            product1.discount = product1.productprice * 10 / 100
        elif product1.productprice < 100000:
            product1.discount = product1.productprice * 15 / 100
        else:
            product1.discount = product1.productprice * 20 / 100
        db.session.commit()
    return render_template("index.html")
