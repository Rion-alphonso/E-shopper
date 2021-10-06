from flask import Flask, render_template, request, session, redirect, url_for, flash, Blueprint
from eshopper import app, db, bcrypt, mail
import random
import os
import math
from eshopper.user.modules import user_login
from eshopper.dashborad.modules import admin, employee, seller, supplier_order,supplier_order_req
from eshopper.purchase.modules import purchase
from eshopper.products.modules import product
from eshopper.utils.modules import Contact
from eshopper.user.forms import RegistrationForm, RequestResetForm, ResetPasswordForm

emp_dash = Blueprint('emp_dash', __name__)


@emp_dash.route("/employee", methods=['GET', 'POST'])
def employee1():
    if ('employee' in session):
        pur = product.query.all()
        emp = employee.query.filter_by(email_id=session['employee']).first()
        return render_template('dashboard/employee/Employee (1).html', title='Register', pur=pur,emp=emp)
    else:
        flash("employee is not registred")
        return redirect(url_for('emp_dash.employee_login'))


@emp_dash.route("/employee_login", methods=['GET', 'POST'])
def employee_login():
    if request.method == 'POST':
        username = request.form.get("username")
        userpass = request.form.get("password")
        login = employee.query.filter_by(email_id=username).first()

        if login and bcrypt.check_password_hash(login.password, userpass):
            session['employee'] = username
            return redirect(url_for('emp_dash.employee1'))
        else:
            flash('email id or password does not exists', 'danger')
    return render_template('dashboard/employee/login-Employee.html', title='Login')


@emp_dash.route("/emp_add_product", methods=['GET', 'POST'])
def add_product():
    global categoryid
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pro = product.query.all()
        if request.method == 'POST':
            f = request.files['file1']
            f.save(os.path.join(app.config['UPLOAD_FOLDER'], f.filename))
            categoryname = request.form.get('category')
            productprice = request.form.get('price')
            if categoryname == 'earphones':
                categoryid = 'proear001'
                tax_rate = 5
                gst = int(productprice) * 5 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'mobilephones':
                categoryid = 'promob002'
                tax_rate = 18
                gst = int(productprice) * 18 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'laptop':
                categoryid = 'prolap003'
                tax_rate = 18
                gst = int(productprice) * 18 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'washingmachine':
                categoryid = 'prowash004'
                tax_rate = 14
                gst = int(productprice) * 14 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'tv':
                categoryid = 'protv005'
                tax_rate = 18
                gst = int(productprice) * 18 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'Watch':
                categoryid = 'prowatch006'
                tax_rate = 7
                gst = int(productprice) * 7 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'mixer':
                tax_rate = 9
                gst = int(productprice) * 9 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'iron':
                tax_rate = 6
                gst = int(productprice) * 6 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
                categoryid = 'proiron008'
            elif categoryname == 'AC':
                categoryid = 'proac009'
                tax_rate = 15
                gst = int(productprice) * 15 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'fan':
                categoryid = 'profan010'
                tax_rate = 18
                gst = int(productprice) * 18 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'fridge':
                categoryid = 'profridge011'
                tax_rate = 12
                gst = int(productprice) * 12 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            elif categoryname == 'cooler':
                categoryid = 'procooler012'
                tax_rate = 10
                gst = int(productprice) * 10 / 100
                costaftertax = int(productprice) + float(gst)
                total = int(productprice) + float(gst)
                profit = int(productprice) + float(gst) * 5 / 100
            pro_info = product(productname=request.form.get('pro_name'),
                               brand=request.form.get('brand'),
                               product_price=request.form.get('pro_price_title'),
                               categoryname=request.form.get('category'),
                               categoryid=categoryid,
                               productprice=request.form.get('price'),
                               supplier=request.form.get('seller'),
                               description=request.form.get('desc'),
                               stock=request.form.get('stock'),
                               tax_rate=tax_rate, gst=gst, costaftertax=costaftertax, total=total, discount="0",
                               status="In stock", profit=profit, profit_per="5", company=request.form.get('brand'),
                               image=f.filename)

            db.session.add(pro_info)
            db.session.commit()
            return redirect('/employee')
        return render_template('dashboard/employee/add_product (1).html',emp=emp)
    else:
        return redirect(url_for('dashboard.employee_login'))


# employee delete products
@emp_dash.route("/emp_product_delete", methods=['GET', 'POST'])
def adm_product_delete():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pro = product.query.all()

        return render_template('dashboard/employee/delete_product (1).html', pro=pro,emp=emp)
    else:
        return redirect(url_for('dashboard.employee_login'))


@emp_dash.route("/emp_delete/<int:sno>")
def emp_delete_pro(sno):
    if ('employee' in session):
        delete = product.query.filter_by(productid=sno).first()
        db.session.delete(delete)
        db.session.commit()
    return redirect('/employee')


@emp_dash.route("/emp_logout")
def logout():
    session.pop('employee')
    return redirect("/home")


@emp_dash.route("/empstock", methods=['GET', 'POST'])
def empstock():

    if ('employee' in session):
        product2 = product.query.all()
        for product1 in product2:
            product1.stock = 25
            db.session.commit()
        return redirect("/employee")


@emp_dash.route("/empavailable", methods=['GET', 'POST'])
def empavailable():
    if ('employee' in session):
        product2 = product.query.all()
        for product1 in product2:
            if product1.stock > 0:
                product1.status = 'In Stock'
                db.session.commit()
        return redirect("/employee")


@emp_dash.route("/manageorder", methods=['GET', 'POST'])
def manageorder():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pur = purchase.query.all()
        return render_template("dashboard/employee/Manage_order.html", pur=pur,emp=emp)


@emp_dash.route("/customerorder", methods=['GET', 'POST'])
def customerorder():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pur = purchase.query.order_by(purchase.sno.desc())
        return render_template("dashboard/employee/customer_order.html", pur=pur,emp=emp)


@emp_dash.route("/customerorderprocess/<int:sno>", methods=['GET', 'POST'])
def customerorderprocess(sno):
    if ('employee' in session):
        pur = purchase.query.filter_by(sno=sno).first()
        pro = product.query.filter_by(productid=sno).first()
        if pur.status == "placed order":
            pur.status = "order packed"
        elif pur.status == "order packed":
            pur.status = "order shipped"
        elif pur.status == "order shipped":
            pur.status = "order delivered"
        elif pur.status == "Requested for Refund":
            pur.status = "Checking for refund"
        else:
            if pur.status == "Checking for refund":
                pur.status = "Refunded"
                pro.stock = pro.stock + 1

        db.session.commit()
        if pur.status == "Refunded":
            pro.stock = pro.stock + 1
            db.session.commit()
        return redirect("/customerorder")



@emp_dash.route("/customer_return", methods=['GET', 'POST'])
def customerorder1():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pur = purchase.query.filter_by(status="Requested for Refund").all()
        return render_template("dashboard/employee/returnorder.html", pur=pur,emp=emp)


@emp_dash.route("/customerorder_return/<int:sno>", methods=['GET', 'POST'])
def customerorder_return(sno):
    if ('employee' in session):
        pur = purchase.query.filter_by(sno=sno).first()
        if pur.status == "Requested for Refund":
            pur.status = "Checking for refund"
        elif pur.status == "Checking for refund":
            pur.status = "Refunded"

        else:
            pur.status = "Refund cancelled"
        db.session.commit()
        return redirect("/customerorder")


@emp_dash.route("/sellerorder", methods=['GET', 'POST'])
def sellerorder():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pur = product.query.all()
        if request.method == "POST":
            for pur in pur:
                stock = request.form.get("stock")
                order = supplier_order(productid=pur.productid, productname=pur.productname,
                                       price=pur.productprice, stock=int(stock), total=pur.total)
                db.session.add(order)
                db.session.commit()

        return render_template("dashboard/employee/supplier_order.html", pur=pur,emp=emp)
    else:
        return redirect("/employee_login")


@emp_dash.route("/sellerorder/<int:sno>", methods=['GET', 'POST'])
def sellerorderid(sno):
    if ('employee' in session):
        pur = product.query.filter_by(productid=sno).first()

        stock = request.form.get("stock")

        order = supplier_order(productid=pur.productid, productname=pur.productname,
                               price=pur.productprice, stock=stock, total=pur.total)
        db.session.add(order)
        db.session.commit()
    return redirect("/sellerorder")


@emp_dash.route("/sellermain", methods=['GET', 'POST'])
def sellermain():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        pur = supplier_order.query.all()
        return render_template("dashboard/employee/supplier_main.html", pur=pur,emp=emp)
    else:
        return redirect("/employee_login")


@emp_dash.route("/sellerorder1", methods=['GET', 'POST'])
def sellerorder1():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        if request.method == "POST":
            id = request.form.get("id")
            order = supplier_order_req(productid=id)
            db.session.add(order)
            db.session.commit()
            return redirect("/sellerorder2")
        return render_template("dashboard/employee/request_stock.html",emp=emp)
    else:
        return redirect("/employee_login")


@emp_dash.route("/sellerorder2", methods=['GET', 'POST'])
def sellerorder2():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('employee' in session):
        sup = supplier_order_req.query.first()
        pur = product.query.filter_by(productid=sup.productid).first()
        if request.method == "POST":

            order = supplier_order(productid=request.form.get("productid"),productname=request.form.get("productname"),price=request.form.get("price"),
                                   stock=request.form.get("stock"),brand=pur.brand,categoryname=pur.categoryname,supplier=pur.company)
            db.session.add(order)
            db.session.commit()
            supplier_order_req.query.delete()
            db.session.commit()
            return redirect("/sellermain")
        return render_template('dashboard/employee/request_product.html', pur=pur, sup=sup,emp=emp)
    else:
        return redirect("/employee_login")


@emp_dash.route("/emp_profit", methods=['GET', 'POST'])
def emp_profit():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    if ('admin' in session):
        pro = product.query.all()
        emp = employee.query.filter_by(email_id=session['employee']).first()
        review = Contact.query.all()
        pur = purchase.query.all()
        totalprice = 0
        total_delivery = 0
        total_discount = 0
        total_tax = 0
        profit = 0
        total = 0
        per_pro_profit = 0
        stock = 0
        for pur in pur:
            total = math.floor(total + pur.productprice + pur.totaltax + pur.profit + pur.delivery_charges + pur.discount)
            totalprice = totalprice + pur.productprice
            total_tax = total_tax + pur.totaltax
            total_delivery = total_delivery + pur.delivery_charges
            total_discount = total_discount + pur.discount
            per_pro_profit = per_pro_profit + pur.profit
            stock = stock + 1
        per_price = totalprice * 100 / total
        per_tax = total_tax * 100 / total
        per_delivery = total_delivery * 100 / total
        per_discount = total_discount * 100 / total
        per_profit = per_pro_profit * 100 / total
        return render_template('dashboard/employee/profit2 (1).html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,
                               total=total,profit=per_pro_profit,sold=stock,emp=emp)
    else:
        return redirect("/employee_login")


@emp_dash.route("/emp_profit3", methods=['GET', 'POST'])
def emp_profit3():
    if ('admin' in session):
        pro = product.query.all()
        emp = employee.query.filter_by(email_id=session['employee']).first()
        review = Contact.query.all()
        pur = purchase.query.all()
        totalprice = 0
        total_delivery = 0
        total_discount = 0
        total_tax = 0
        profit = 0
        total = 0
        per_pro_profit = 0
        stock = 0
        for pur in pur:
            total = math.floor(total + pur.productprice + pur.totaltax + pur.profit + pur.delivery_charges + pur.discount)
            totalprice = totalprice + pur.productprice
            total_tax = total_tax + pur.totaltax
            total_delivery = total_delivery + pur.delivery_charges
            total_discount = total_discount + pur.discount
            per_pro_profit = per_pro_profit + pur.profit
            stock = stock + 1
        per_price = totalprice * 100 / total
        per_tax = total_tax * 100 / total
        per_delivery = total_delivery * 100 / total
        per_discount = total_discount * 100 / total
        per_profit = per_pro_profit * 100 / total
        return render_template('dashboard/employee/emp_profit_year.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,
                               total=total,profit=per_pro_profit,sold=stock,emp=emp)
    else:
        return redirect('/employee_login')


@emp_dash.route("/emp_profit4", methods=['GET', 'POST'])
def emp_profit4():
    if ('admin' in session):
        pro = product.query.all()
        emp = employee.query.filter_by(email_id=session['employee']).first()
        review = Contact.query.all()
        pur = purchase.query.all()
        totalprice = 0
        total_delivery = 0
        total_discount = 0
        total_tax = 0
        profit = 0
        total = 0
        per_pro_profit = 0
        stock = 0
        for pur in pur:
            total = math.floor(total + pur.productprice + pur.totaltax + pur.profit + pur.delivery_charges + pur.discount)
            totalprice = totalprice + pur.productprice
            total_tax = total_tax + pur.totaltax
            total_delivery = total_delivery + pur.delivery_charges
            total_discount = total_discount + pur.discount
            per_pro_profit = per_pro_profit + pur.profit
            stock = stock + 1
        per_price = totalprice * 100 / total
        per_tax = total_tax * 100 / total
        per_delivery = total_delivery * 100 / total
        per_discount = total_discount * 100 / total
        per_profit = per_pro_profit * 100 / total
        pur1 =purchase.query.all()
        return render_template('dashboard/employee/emp_profit_day.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,
                               total=total,profit=per_pro_profit,sold=stock,pur=pur1,emp=emp)
    else:
        return redirect("/employee_login")


@emp_dash.route("/emp_edit_pro", methods=['GET', 'POST'])
def emp_edit():
    emp = employee.query.filter_by(email_id=session['employee']).first()
    pro = product.query.all()
    return render_template('dashboard/admin/emp_edit_product.html',pro=pro,emp=emp)


@emp_dash.route("/emp_edit_pro/<int:sno>", methods=['GET', 'POST'])
def emp_edit_ind(sno):
    pro = product.query.filter_by(productid=sno).first()
    if request.method == 'POST':
        f = request.files['file1']
        f.save(os.path.join(app.config['UPLOAD_FOLDER'], f.filename))
        productname=request.form.get('pro_name')
        brand=request.form.get('brand')
        product_price=request.form.get('pro_price_title')
        categoryname=request.form.get('category')
        productprice=request.form.get('price')
        supplier=request.form.get('seller')
        description=request.form.get('desc')
        stock=request.form.get('stock')
        pro.productname=productname
        pro.brand=brand
        pro.categoryname=categoryname
        pro.productprice=productprice
        pro.product_price=product_price
        pro.supplier=supplier
        pro.description=description
        pro.stock=stock
        pro.image=f.filename
        db.session.commit()
        return redirect("/emp_edit_pro")
    return render_template('dashboard/admin/emp_edt_ind_product.html',pro=pro)


@emp_dash.route("/profile_emp", methods=['GET', 'POST'])
def profile_emp():
    if ('admin' in session):
        emp = employee.query.filter_by(email_id=session['employee']).first()
        if request.method == 'POST':
            f = request.files['file1']
            f.save(os.path.join('F:\\PycharmProjects\\flask-eshopper\\eshopper\\eshopper\\static\\images\\employee',
                                f.filename))
            emp.image = f.filename
            db.session.commit()
        return render_template('dashboard/employee/profile_emp.html',emp=emp)
    else:
        return redirect(url_for('dashboard.employee_login'))