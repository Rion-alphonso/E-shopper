from flask import Flask, render_template, request, session, redirect, url_for, flash, Blueprint
from eshopper import  app, db, bcrypt, mail
from eshopper.user.modules import user_login
import math
from eshopper.dashborad.modules import admin, employee, seller,supplier_order
from eshopper.products.modules import product
from eshopper.purchase.modules import purchase
from eshopper.utils.modules import Contact
import os

from eshopper.user.forms import RegistrationForm, RequestResetForm, ResetPasswordForm

seller_dash = Blueprint('seller_dash', __name__)



@seller_dash.route("/seller", methods=['GET', 'POST'])
def seller1():
    if ('seller' in session):
        pur = purchase.query.filter_by().all()
        sup = seller.query.filter_by(email=session['seller']).first()
        return render_template('dashboard/supplier/supplier (1).html', title='Register', pur=pur, sup=sup)
    else:
        return redirect(url_for('seller_dash.seller_login'))


@seller_dash.route("/seller_login", methods=['GET', 'POST'])
def seller_login():
    if request.method == 'POST':
        username = request.form.get("name")
        userpass = request.form.get("password")
        login = seller.query.filter_by(email=username).first()

        if login and bcrypt.check_password_hash(login.password, userpass):
            session['seller'] = username
            return redirect("/seller")
        else:
            flash('email id or password does not exists', 'danger')

    return render_template('dashboard/supplier/sup_login.html', title='Login')


@seller_dash.route("/seller_register", methods=['GET', 'POST'])
def seller_register():
    sup = seller.query.filter_by(email=session['seller']).first()
    if ('seller' in session):
        return redirect('/seller')
    if request.method == 'POST':
        email = request.form.get('email')
        phone = request.form.get('phone')
        hashed_password = bcrypt.generate_password_hash(request.form.get('password')).decode('utf-8')
        firstname = request.form.get('firstname')
        lastname = request.form.get('lastname')
        city = request.form.get('city')
        state = request.form.get('state')
        pincode = request.form.get('pincode')
        bank = request.form.get('bank')
        accholname = request.form.get('acc_hol_name')

        accno = request.form.get('accno')
        ifsccode = request.form.get('ifsc')
        companyname = request.form.get('comname')
        comaddress = request.form.get('comaddress')
        seller_info = seller(fullname=firstname+lastname, comname=companyname, email=email, phone=phone,verify="unverified",
                               city=city, state=state, pincode=pincode, bank=bank,comaddress=comaddress,
                                acc_hol_name=accholname,accno=accno,ifsc=ifsccode,image="default.jpg",
                               password=hashed_password)
        db.session.add(seller_info)
        db.session.commit()
        flash('Your account has been created! You are now able to log in', 'success')
        return redirect('/seller_login')
    return render_template('dashboard/supplier/supp_reg.html', title='Register',sup=sup)


@seller_dash.route("/sup_add_product", methods=['GET', 'POST'])
def sup_add_product():
    if ('seller' in session):
        sup = seller.query.filter_by(email=session['seller']).first()
        if request.method == 'POST':
            f = request.files['file1']
            f.save(os.path.join(app.config['UPLOAD_FOLDER'],f.filename))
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
                               product_price =request.form.get('pro_price_title'),
                               categoryname=request.form.get('category'),
                               productprice=request.form.get('price'),
                               supplier=request.form.get('seller'),
                               description=request.form.get('desc'),
                               stock=request.form.get('stock'),
                               tax_rate=tax_rate, gst=gst, costaftertax=costaftertax, total=total, discount="0",
                               status="In stock", profit=profit, profit_per="5", company=request.form.get('brand'),
                               image=f.filename)
            db.session.add(pro_info)
            db.session.commit()
            return redirect('/seller')
        return render_template('dashboard/supplier/add_product2 (1).html',sup=sup)
    else:
        return redirect(url_for('dashboard.seller_login'))


# admin delete products
@seller_dash.route("/sup_product_delete", methods=['GET', 'POST'])
def sup_product_delete():
    if ('seller' in session):
        sup = seller.query.filter_by(email=session['seller']).first()
        pur = product.query.all()
        return render_template('dashboard/supplier/delete_product2 (1).html',pur=pur,sup=sup)
    else:
        return redirect(url_for('dashboard.admin_login'))


@seller_dash.route("/sup_delete/<int:sno>")
def sup_delete_pro(sno):
    if ('seller' in session):
        delete = product.query.filter_by(productid=sno).first()
        db.session.delete(delete)
        db.session.commit()
        return redirect('/seller')


@seller_dash.route("/seller_logout")
def logout():
    session.pop('seller')
    return redirect("/home")


@seller_dash.route("/sup_manage")
def sup_manage():
    if ('seller' in session):
        sup = seller.query.filter_by(email=session['seller']).first()
        sel = seller.query.filter_by(email=session['seller']).first()
        pur = supplier_order.query.filter_by(supplier=sel.comname).all()
        return render_template('dashboard/supplier/supplier_manage_order.html',pur=pur,sel=sel,sup=sup)
    else:
        return redirect('/seller_login')


@seller_dash.route("/reject/<int:sno>")
def sup_reject_pro(sno):
    if ('seller' in session):
        order = supplier_order.query.filter_by(productid=sno).first()
        order.status = "rejected"
        db.session.commit()
        return redirect('/seller')


@seller_dash.route("/accept/<int:sno>")
def sup_accept_pro(sno):
    if ('seller' in session):
        order = supplier_order.query.filter_by(productid=sno).first()
        pro = product.query.filter_by(productid=sno).first()
        pro.stock = pro.stock + order.stock
        order.status = "accepted"
        db.session.commit()

        return redirect('/seller')


@seller_dash.route("/sup_edit_pro", methods=['GET', 'POST'])
def sup_edit():
    pro = product.query.all()
    sup = seller.query.filter_by(email=session['seller']).first()
    return render_template('dashboard/admin/sup_edit_product.html',pro=pro,sup=sup)


@seller_dash.route("/sup_edit_pro/<int:sno>", methods=['GET', 'POST'])
def sup_edit_ind(sno):
    pro = product.query.filter_by(productid=sno).first()
    if request.method == 'POST':
        f = request.files['file1']
        f.save(os.path.join(app.config['UPLOAD_FOLDER'], f.filename))
        productname = request.form.get('pro_name')
        brand = request.form.get('brand')
        product_price = equest.form.get('pro_price_title')
        categoryname = request.form.get('category')
        productprice = request.form.get('price')
        supplier = request.form.get('seller')
        description = request.form.get('desc')
        stock = request.form.get('stock')
        pro.productname = productname
        pro.brand = brand
        pro.categoryname = categoryname
        pro.productprice = productprice
        pro.product_price = product_price
        pro.supplier = supplier
        pro.description = description
        pro.stock = stock
        pro.image = f.filename
        db.session.commit()
        return redirect("/sup_edit_pro")
    return render_template('dashboard/admin/sup_edt_ind_product.html',pro=pro)


@seller_dash.route("/profile_sup", methods=['GET', 'POST'])
def profile_sup():
    if ('seller' in session):
        sup = seller.query.filter_by(email=session['seller']).first()
        if request.method == 'POST':
            f = request.files['file1']
            f.save(os.path.join('F:\\PycharmProjects\\flask-eshopper\\eshopper\\eshopper\\static\\images\\seller',
                                f.filename))
            sup.image = f.filename
            db.session.commit()
        return render_template('dashboard/supplier/profile_sup.html',sup=sup)
    else:
        return redirect(url_for('dashboard.admin_login'))

@seller_dash.route("/sup_profit", methods=['GET', 'POST'])
def sup_profit():
    if ('seller' in session):
        pro = product.query.all()
        sup = seller.query.filter_by(email=session['seller']).first()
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
        return render_template('dashboard/supplier/profit3 (1).html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,
                               total=total,profit=per_pro_profit,sold=stock,sup=sup)
    else:
        return redirect("/seller_login")


@seller_dash.route("/sup_profit3", methods=['GET', 'POST'])
def sup_profit3():
    if ('seller' in session):
        pro = product.query.all()
        sup = seller.query.filter_by(email=session['seller']).first()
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
        return render_template('dashboard/supplier/sup_profit_year.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,
                               total=total,profit=per_pro_profit,sold=stock,sup=sup)
    else:
        return redirect('/seller_login')


@seller_dash.route("/sup_profit4", methods=['GET', 'POST'])
def sup_profit4():
    if ('seller' in session):
        sup = seller.query.filter_by(email=session['seller']).first()
        pro = product.query.filter_by(company=sup.comname).first()
        review = Contact.query.all()
        pur = purchase.query.filter_by(seller=sup.comname).all()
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
        return render_template('dashboard/supplier/sup_profit_day.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,
                               total=total,profit=per_pro_profit,sold=stock,pur=pur1,sup=sup)
    else:
        return redirect("/seller_login")
