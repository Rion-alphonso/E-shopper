
from eshopper import db


class product(db.Model):
    productid = db.Column(db.Integer, primary_key=True)
    productname = db.Column(db.String(500), nullable=False)
    productprice = db.Column(db.String(25), nullable=False)
    categoryname= db.Column(db.String(25), nullable=True)
    categoryid = db.Column(db.String(25), nullable=False)
    supplier = db.Column(db.String(25), nullable=False)
    product_price = db.Column(db.String(25), nullable=False)
    description = db.Column(db.String(5000), nullable=False)
    tax_rate = db.Column(db.String(25), nullable=False)
    gst = db.Column(db.String(10), nullable=False)
    discount = db.Column(db.String(25), nullable=False)
    status = db.Column(db.String(10), nullable=False)
    costaftertax = db.Column(db.String(10), nullable=False)
    image = db.Column(db.String(25), nullable=False)
    brand = db.Column(db.String(12), nullable=True)
    stock = db.Column(db.String(25), nullable=True)
    profit = db.Column(db.Float(50), nullable=True)
    profit_per = db.Column(db.Integer, nullable=True)
    total = db.Column(db.String(25), nullable=True)
    company = db.Column(db.String(50), nullable=True)

class review(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, nullable=False)
    firstname = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), nullable=False)
    review = db.Column(db.String(5000), nullable=True)
    image = db.Column(db.String(5000), nullable=True)
    date = db.Column(db.String(50), nullable=False)


class Offers(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    productid = db.Column(db.Integer, nullable=False)
    productname = db.Column(db.String(500), nullable=False)
    old_price = db.Column(db.Float(25), nullable=False)
    new_price = db.Column(db.Float(25), nullable=False)
    offer_per = db.Column(db.Float(25), nullable=True)
    total = db.Column(db.Float(25), nullable=False)
    image = db.Column(db.String(500), nullable=False)