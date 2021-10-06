
from eshopper import db


class admin(db.Model):
    admin_sno=db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(500), nullable=False)


class employee(db.Model):

    employee_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    address = db.Column(db.String(50), nullable=False)
    phone_number = db.Column(db.Integer, nullable=False)
    email_id = db.Column(db.String(50), nullable=False)
    verify = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(500), nullable=False)


class seller(db.Model):
    supplier_id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(50), nullable=False)
    city = db.Column(db.String(50), nullable=False)
    state = db.Column(db.String(50), nullable=False)
    bank = db.Column(db.String(50), nullable=False)
    acc_hol_name = db.Column(db.String(50), nullable=False)
    accno = db.Column(db.Integer, nullable=False)
    ifsc = db.Column(db.Integer, nullable=False)
    email = db.Column(db.String(50), nullable=False)
    verify = db.Column(db.String(50), nullable=False)
    comname = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.Integer, nullable=False)
    pincode = db.Column(db.Integer, nullable=False)
    comaddress = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(100), nullable=False)
    image = db.Column(db.String(500), nullable=False)



class supplier_order(db.Model):
    productid = db.Column(db.Integer, primary_key=True)
    productname = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float(50), nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    total = db.Column(db.Float, nullable=False)
    brand = db.Column(db.String(50), nullable=False)
    categoryname = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), nullable=True)
    supplier = db.Column(db.String(50), nullable=True)


class supplier_order_req(db.Model):
    productid = db.Column(db.Integer, primary_key=True)