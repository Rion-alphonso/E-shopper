
from flask import Flask,Blueprint
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail
import json
from flask_bcrypt import Bcrypt


with open('eshopper/config.json', 'r') as c:
    params = json.load(c)["params"]
app = Flask(__name__)
app.config['SECRET_KEY'] = "super-secret-key"
app.config['UPLOAD_FOLDER'] = params['upload_location']
app.config['SQLALCHEMY_DATABASE_URI'] = params['local_uri']
app.static_folder = 'static'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

app.config.update(
        MAIL_SERVER='smtp.gmail.com',
        MAIL_PORT='465',
        MAIL_USE_SSL=True,
        MAIL_USERNAME=params['gmail-user'],
        MAIL_PASSWORD=params['gmail-password']
    )
mail = Mail(app)

from eshopper.user.routes import user
from eshopper.home.routes import home
from eshopper.products.routes import products
from eshopper.utils.routes import utils
from eshopper.chatbot.routes import chatbot1
from eshopper.wishlist.routes import wishlist
from eshopper.cart1.routes import cart
from eshopper.purchase.routes import buy
from eshopper.discount.routes import discount
from eshopper.help.routes import help
from eshopper.tax.routes import tax
from eshopper.dashborad.admin import admin_dash
from eshopper.dashborad.employee import emp_dash
from eshopper.dashborad.seller import seller_dash


app.register_blueprint(user)
app.register_blueprint(home)
app.register_blueprint(products)
app.register_blueprint(utils)
app.register_blueprint(chatbot1)
app.register_blueprint(wishlist)
app.register_blueprint(cart)
app.register_blueprint(buy)
app.register_blueprint(discount)
app.register_blueprint(tax)
app.register_blueprint(help)
app.register_blueprint(admin_dash)
app.register_blueprint(emp_dash)
app.register_blueprint(seller_dash)