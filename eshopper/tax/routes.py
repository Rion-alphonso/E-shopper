from flask import render_template,redirect,flash, Blueprint
from eshopper.products.modules import product
from eshopper import db

tax = Blueprint('tax', __name__)

# for individual item
@tax.route("/tax", methods=['GET', 'POST'])
def tax2():
    product2 = product.query.all()
    for product1 in product2:
        if product1.productprice < 500:
            product1.gst = 0.0
            product1.tax_rate = 0.0
            product1.costaftertax = product1.productprice + 0.0
            product1.total = product1.productprice + product1.gst - product1.discount
        elif product1.productprice < 1000:
            product1.gst = product1.productprice * 7 / 100
            product1.tax_rate = 7.0
            product1.costaftertax = product1.productprice + product1.gst
            product1.total = product1.productprice + product1.gst - product1.discount
        elif product1.productprice < 10000:
            product1.gst = product1.productprice * 12 / 100
            product1.tax_rate = 12.0
            product1.costaftertax = product1.productprice + product1.gst
            product1.total = product1.productprice + product1.gst - product1.discount
        elif product1.productprice < 100000:
            product1.gst = product1.productprice * 17 / 100
            product1.tax_rate = 17.0
            product1.costaftertax = product1.productprice + product1.gst
            product1.total = product1.productprice + product1.gst - product1.discount
        else:
            product1.gst = product1.productprice * 21 / 100
            product1.tax_rate = 21.0
            product1.costaftertax = product1.productprice + product1.gst
            product1.total = product1.productprice + product1.gst - product1.discount
        db.session.commit()
    return redirect("/home")


@tax.route("/stock", methods=['GET', 'POST'])
def stock():
    product2 = product.query.all()
    for product1 in product2:
        product1.stock = 25
        db.session.commit()
    return redirect("/home")


@tax.route("/available", methods=['GET', 'POST'])
def available():
    product2 = product.query.all()
    for product1 in product2:
        if product1.stock > 0:
            product1.status = 'In Stock'
            db.session.commit()
    return redirect("/home")


@tax.route("/category_id", methods=['GET', 'POST'])
def category_id():
    product2 = product.query.all()
    for product1 in product2:
        if product1.categoryname == 'earphones':
            product1.categoryid = 'proear001'
            db.session.commit()
        elif product1.categoryname == 'mobilephones':
            product1.categoryid = 'promob002'
            db.session.commit()
        elif product1.categoryname == 'laptop':
            product1.categoryid = 'prolap003'
            db.session.commit()
        elif product1.categoryname == 'washingmachine':
            product1.categoryid = 'prowash004'
            db.session.commit()
        elif product1.categoryname == 'tv':
            product1.categoryid = 'protv005'
            db.session.commit()
        elif product1.categoryname == 'Watch':
            product1.categoryid = 'prowatch006'
            db.session.commit()
        elif product1.categoryname == 'mixer':
            product1.categoryid = 'promix007'
            db.session.commit()
        elif product1.categoryname == 'iron':
            product1.categoryid = 'proiron008'
            db.session.commit()
        elif product1.categoryname == 'AC':
            product1.categoryid = 'proac009'
            db.session.commit()
        elif product1.categoryname == 'fan':
            product1.categoryid = 'profan010'
            db.session.commit()
        elif product1.categoryname == 'fridge':
            product1.categoryid = 'profridge011'
            db.session.commit()
        elif product1.categoryname == 'cooler':
            product1.categoryid = 'procooler012'
            db.session.commit()
    return redirect("/home")