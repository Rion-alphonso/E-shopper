from flask import (render_template, request, session,
                   redirect, url_for, flash, Blueprint, make_response)
from eshopper.products.modules import product
from eshopper.user.modules import user_login
from eshopper.cart1.modules import Cart
from eshopper.purchase.modules import purchase, temp_purchase, payment_details
from eshopper import app, db, bcrypt, params
import pdfkit

help = Blueprint('help', __name__)


# for individual item
@help.route("/help")
def add_discount():

    return render_template("help/help.html")
