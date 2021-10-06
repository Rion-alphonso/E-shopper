from flask import Flask, render_template, request, session, redirect, url_for, flash, Blueprint
from eshopper import app, db, bcrypt, mail
import math
import os
import smtplib
import imghdr
from email.message import EmailMessage
import json
from eshopper.user.modules import user_login
from eshopper.utils.modules import Contact
from eshopper.products.modules import product, Offers
from eshopper.dashborad.modules import admin, employee, seller
from eshopper.purchase.modules import purchase


admin_dash = Blueprint('admin_dash', __name__)
with open('eshopper/config.json', 'r') as c:
    params = json.load(c)["params"]
app.config['UPLOAD_FOLDER'] = params['upload_location']


# main admin page
@admin_dash.route("/admin", methods=['GET', 'POST'])
def admin1():
    if ('admin' in session):
        pur = purchase.query.all()
        adm = admin.query.first()
        review = Contact.query.all()

        return render_template('dashboard/admin/Admin (1).html', title='Register', pur=pur,adm=adm,
                                review=review)
    else:
        return redirect('/admin_login')


# admin login page
@admin_dash.route("/admin_login", methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form.get("username")
        userpass = request.form.get("password")
        login = admin.query.first()

        if login and bcrypt.check_password_hash(login.password, userpass):
            session['admin'] = username
            return redirect(url_for('admin_dash.admin1'))
        else:
            flash('email id or password does not exists', 'danger')
    return render_template('dashboard/admin/login.html', title='Login')


@admin_dash.route("/adminpass", methods=['GET', 'POST'])
def admin_pass():
    adm = admin.query.first()
    userpass = "eshopper"
    password = bcrypt.generate_password_hash(userpass).decode('utf-8')
    adm.password = password
    db.session.commit()
    return redirect("/admin_login")


# admin account
@admin_dash.route("/admin_account", methods=['GET', 'POST'])
def admin_account():
    try:
        loginn = user_login.query.filter_by(email=session['user']).first()
        if ('user' in session):
            review = Contact.query.all()
            return render_template('profile.html', loginn=loginn,review=review)
        else:
            return redirect(url_for('user,login'))
    except:
        flash('User is not logged in', 'danger')
        return redirect(url_for('user.login'))


# in admin employee button
@admin_dash.route("/admin_employee", methods=['GET', 'POST'])
def admin_employee():
    if ('admin' in session):
        pur = employee.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/adm_emp.html', title='Register', pur=pur, adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# in admin add employee
@admin_dash.route("/add_emp", methods=['GET', 'POST'])
def add_emp():
    if ('admin' in session):
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':

            emp_name = request.form.get('emp_name')
            email = request.form.get('email')
            phone = request.form.get('phone')

            address = request.form.get('address')
            password = request.form.get('password')
            hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
            user_info = employee( name=emp_name, email_id=email, phone_number=phone,
                                  address=address, password=hashed_password,verify="unverified",image="default.jpg")
            db.session.add(user_info)
            db.session.commit()

        return render_template('dashboard/admin/add_emp.html',adm=adm,review=review)
    else:
        flash('User is not logged in', 'danger')
        return redirect(url_for('dashboard.admin_login'))


# delete admin employee page
@admin_dash.route("/delete_emp", methods=['GET', 'POST'])
def delete_emp_page():
    if ('admin' in session):
        emp = employee.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin//delete_emp.html',adm=adm, emp=emp,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# delete button logic
@admin_dash.route("/delete_emp/<int:sno>", methods=['GET', 'POST'])
def delete_emp(sno):
    if ('admin' in session):
        emp = employee.query.filter_by(sno=sno).first()
        db.session.delete(emp)
        db.session.commit()
        return render_template('dashboard/admin/delete_emp.html', emp=emp)
    else:
        return redirect(url_for('dashboard.admin_login'))


# verify employee page
@admin_dash.route("/verify", methods=['GET', 'POST'])
def verify_emp_page():
    if ('admin' in session):
        emp = employee.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/verify_emp.html', emp=emp,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# verify employee button logic
@admin_dash.route("/verify/<int:sno>", methods=['GET', 'POST'])
def verify_emp(sno):
    if ('admin' in session):
        emp = employee.query.filter_by(employee_id=sno).first()
        if emp.verify == "unverified":
            emp.verify = "verified"
            db.session.commit()
        else:
            emp.verify = "unverified"
        return redirect('/verify')
    else:
        return redirect(url_for('dashboard.admin_login'))


# unverify employee button logic
@admin_dash.route("/unverify/<int:sno>", methods=['GET', 'POST'])
def unverify_emp(sno):
    if ('admin' in session):
        emp = employee.query.filter_by(employee_id=sno).first()
        if emp.verify == "verified":
            emp.verify = "unverified"
            db.session.commit()
        else:
            emp.verify = "unverified"
        return redirect('/verify')
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin logout logic
@admin_dash.route("/admin_logout")
def logout():
    session.pop('admin')
    return redirect("/home")


# admin seller page
@admin_dash.route("/admin_seller", methods=['GET', 'POST'])
def admin_seller():
    if ('admin' in session):
        sel = seller.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/adm_sup.html', title='Register', sel=sel,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin delete supplier page
@admin_dash.route("/delete_sup", methods=['GET', 'POST'])
def delete_sup_page():
    if ('admin' in session):
        sup = seller.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/delete_sup.html', sup=sup,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin delete supplier button logic
@admin_dash.route("/delete_sup/<int:sno>", methods=['GET', 'POST'])
def delete_sup(sno):
    if ('admin' in session):
        sup = seller.query.filter_by(supplier_id=sno).first()
        db.session.delete(sup)
        db.session.commit()
        return redirect('/delete_sup')
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin supplier page
@admin_dash.route("/sup_verify", methods=['GET', 'POST'])
def verify_sup_page():
    if ('admin' in session):
        sup = seller.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/verify_sup.html', sup=sup,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin supplier verify button logic
@admin_dash.route("/sup_verify/<int:sno>", methods=['GET', 'POST'])
def verify_sup(sno):
    if ('admin' in session):
        sup = seller.query.filter_by(supplier_id=sno).first()
        if sup.verify == "unverified":
            sup.verify = "verified"
            db.session.commit()
        else:
            sup.verify = "verified"
        return redirect('/sup_verify')
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin supplier unverify button logic
@admin_dash.route("/sup_unverify/<int:sno>", methods=['GET', 'POST'])
def unverify_sup(sno):
    if ('admin' in session):
        sup = seller.query.filter_by(supplier_id=sno).first()
        if sup.verify == "verified":
            sup.verify = "unverified"
            db.session.commit()
        else:
            sup.verify = "unverified"
        return redirect('/sup_verify')
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin product page
@admin_dash.route("/adm_product_page", methods=['GET', 'POST'])
def adm_product_page():
    if ('admin' in session):
        pur = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/Manage_product.html', pur=pur,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin add products
@admin_dash.route("/add_product", methods=['GET', 'POST'])
def add_product():
    if ('admin' in session):
        adm = admin.query.first()
        pro = product.query.all()
        review = Contact.query.all()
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
                               tax_rate=tax_rate,gst=gst,costaftertax=costaftertax,total=total,discount="0",
                               status="In stock",profit=profit,profit_per="5",company=request.form.get('brand'),
                               image=f.filename)

            db.session.add(pro_info)
            db.session.commit()
            return redirect('/adm_product_page')
        return render_template('dashboard/admin/adm_add_product (1).html',adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# admin delete products
@admin_dash.route("/adm_product_delete", methods=['GET', 'POST'])
def adm_product_delete():
    if ('admin' in session):
        pro = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/adm_delete_product.html', pro=pro,adm=adm,review=review)
    else:
        return redirect("/admin_login")


# admin delete products button logic
@admin_dash.route("/adm_delete/<int:sno>")
def adm_delete_pro(sno):
    if ('admin' in session):
        delete = product.query.filter_by(productid=sno).first()
        db.session.delete(delete)
        db.session.commit()
    return redirect('/adm_product_delete')


# admin user page
@admin_dash.route("/adm_user", methods=['GET', 'POST'])
def adm_user():
    if ('admin' in session):
        user = user_login.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/user.html', user=user,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


# for changing tax

@admin_dash.route("/addtaxpage2", methods=['GET', 'POST'])
def addtaxpage2():
    if ('admin' in session):
        product2 = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            tax_value = request.form.get('product')
            new_tax = request.form.get('rate')
            float(new_tax)
            for product2 in product2:
                if tax_value == 'mobilephones':
                    product2.tax_rate = new_tax
                    product2.gst = product2.productprice * float(new_tax) / 100
                    product2.costaftertax = product2.productprice + product2.gst
                    product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'earphones':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'wired_earphones':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'laptop':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'washingmachine':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'tv':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'fan':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'Watch':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'mixer':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'iron':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'Ac':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'Fridge':
                        product2.tax_rate = new_tax
                        product2.gst = product2.productprice * float(new_tax) / 100
                        product2.costaftertax = product2.productprice + product2.gst
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                else:
                        if tax_value == 'cooler':
                            product2.tax_rate = new_tax
                            product2.gst = product2.productprice * float(new_tax) / 100
                            product2.costaftertax = product2.productprice + product2.gst
                            product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                db.session.commit()
            return redirect("/adm_product_page")
        return render_template('dashboard/admin/tax1.html',adm=adm,review=review )
    else:
        return redirect(url_for('dashboard.admin_login'))



@admin_dash.route("/addtaxpage", methods=['GET', 'POST'])
def addtaxpage():
    if ('admin' in session):
        product2 = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            tax_value = request.form.get('product')
            new_tax = request.form.get('rate')
            float(new_tax)
            for product2 in product2:
                if product2.categoryname == tax_value:
                    product2.tax_rate = new_tax
                    product2.gst = product2.productprice * float(new_tax) / 100
                    product2.costaftertax = product2.productprice + product2.gst
                    product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                db.session.commit()
            return redirect("/adm_product_page")
        return render_template('dashboard/admin/tax1.html', adm=adm, review=review)
    else:
        return redirect(url_for('admin_dash.admin_login'))

# for changing discount
@admin_dash.route("/adddiscountpage", methods=['GET', 'POST'])
def adddiscountpage():
    if ('admin' in session):
        product2 = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            tax_value = request.form['ProductPrice']
            discount1 = request.form.get('discount')
            float(discount1)
            for product2 in product2:
                if tax_value == 'five':
                    if product2.productprice < 500:
                        product1.discount = 0.0
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'thousand':
                    if product2.productprice > 500 and product2.productprice < 1000:
                        product2.discount = product2.productprice * float(discount1) / 100
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'ten':
                    if product2.productprice > 1000 and product2.productprice < 10000:
                        product2.discount = product2.productprice * float(discount1) / 100
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                elif tax_value == 'lak':
                    if product2.productprice > 10000 and product2.productprice < 100000:
                        product2.discount = product2.productprice * float(discount1) / 100
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                else:
                    if product2.productprice > 100000:
                        product2.discount = product2.productprice * float(discount1) / 100
                        product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                db.session.commit()
            return redirect("/adm_product_page")
        return render_template('dashboard/admin/discount.html',adm=adm,review=review )
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/adm_profit", methods=['GET', 'POST'])
def adm_profit():
    if ('admin' in session):
        pro = product.query.all()
        adm = admin.query.first()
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
        return render_template('dashboard/admin/adm_profit.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,adm=adm,
                               total=total,profit=per_pro_profit,sold=stock)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/adm_profit3", methods=['GET', 'POST'])
def adm_profit3():
    if ('admin' in session):
        pro = product.query.all()
        adm = admin.query.first()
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
        return render_template('dashboard/admin/adm_profit_year.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,adm=adm,
                               total=total,profit=per_pro_profit,sold=stock)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/adm_profit4", methods=['GET', 'POST'])
def adm_profit4():
    if ('admin' in session):
        pro = product.query.all()
        adm = admin.query.first()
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
        return render_template('dashboard/admin/adm_profit_day.html', per_price=per_price, per_tax=per_tax,review=review,
                               per_delivery=per_delivery, per_discount=per_discount, per_profit=per_profit,adm=adm,
                               total=total,profit=per_pro_profit,sold=stock,pur=pur1)
    else:
        return redirect(url_for('dashboard.admin_login'))

@admin_dash.route("/total_ind_profit", methods=['GET', 'POST'])
def adm_profit1():
    if ('admin' in session):
        pro = product.query.all()

        for pro in pro:
            profit_pro = pro.productprice * pro.profit_per / 100
            pro.profit = profit_pro
            pro.total = pro.total + pro.profit
        db.session.commit()
        return redirect("/admin")
    else:
        return redirect("/admin_login")


@admin_dash.route("/ind_profit", methods=['GET', 'POST'])
def adm_profit2():
    if ('admin' in session):
        pro = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            profit = request.form.get("profit")
            for pro in pro:
                pro.profit_per = profit
            db.session.commit()
            adm_profit1()
            return redirect("/admin")
        return render_template('dashboard/admin/ind_profit.html',adm=adm,review=review)
    else:
        return redirect("/admin_login")

@admin_dash.route("/adm_edit_pro", methods=['GET', 'POST'])
def adm_edit():
    pro = product.query.all()
    adm = admin.query.first()
    review = Contact.query.all()
    return render_template('dashboard/admin/adm_edit_product.html',pro=pro,adm=adm,review=review)


@admin_dash.route("/adm_edit_pro/<int:sno>", methods=['GET', 'POST'])
def adm_edit_ind(sno):
    pro = product.query.filter_by(productid=sno).first()
    adm = admin.query.first()
    review = Contact.query.all()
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
        return redirect("/adm_edit_pro")
    return render_template('dashboard/admin/adm_edt_ind_product.html',pro=pro,adm=adm,review=review)


@admin_dash.route("/offer_page", methods=['GET', 'POST'])
def offer_page():
    if ('admin' in session):
        offer = Offers.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/offerpage.html',offer=offer,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/add_offer", methods=['GET', 'POST'])
def addoffer():
    if ('admin' in session):
        product1 = product.query.all()
        offer1 = Offers.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            offer = request.form.get('product')
            new_offer = request.form.get('rate')
            float(new_offer)
            product2 = product.query.filter_by(categoryname=offer).all()
            for product2 in product2:
                product2.discount = float(new_offer) * product2.discount / 100
                new_price = product2.productprice - (float(new_offer) * product2.productprice / 100)
                product2.total = product2.productprice + product2.gst - product2.discount + product2.profit
                total = math.floor(new_price + product2.gst - product2.discount + product2.profit)
                new_add = Offers(productid=product2.productid,productname=product2.productname,
                                 old_price=product2.productprice,new_price=new_price,offer_per=new_offer,total=total,
                                 image=product2.image)
                db.session.add(new_add)
            db.session.commit()
            return redirect("/adm_product_page")
        return render_template('dashboard/admin/offers1.html',adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/offer_page1", methods=['GET', 'POST'])
def offer_page1():
    if ('admin' in session):
        pro = product.query.all()
        adm = admin.query.first()
        review = Contact.query.all()
        return render_template('dashboard/admin/adm_ind_offer.html',pro=pro,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))



@admin_dash.route("/offer_page/<int:sno>", methods=['GET', 'POST'])
def offer_page3(sno):
    if ('admin' in session):
        pro = product.query.filter_by(productid=sno).first()
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            new_offer = request.form.get('offer')
            float(new_offer)
            new_price = pro.productprice - (float(new_offer) * pro.productprice / 100)
            total = math.floor(new_price + pro.gst - pro.discount + pro.profit)
            add = Offers(productid=pro.productid,productname=pro.productname,old_price=pro.productprice,
                         new_price=new_price,total=total,offer_per=new_offer,image=pro.image)
            db.session.add(add)
            db.session.commit()
            return redirect("/offer_page")
        return render_template('dashboard/admin/adm_offers.html',pro=pro,adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/adm_offer_delete/<int:sno>")
def adm_delete_offer(sno):
    if ('admin' in session):
        delete = Offers.query.filter_by(productid=sno).first()
        db.session.delete(delete)
        db.session.commit()
    return redirect('/offer_page')


@admin_dash.route("/profile_adm", methods=['GET', 'POST'])
def profile_adm():
    if ('admin' in session):
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == 'POST':
            f = request.files['file1']
            f.save(os.path.join('F:\\PycharmProjects\\flask-eshopper\\eshopper\\eshopper\\static\\images\\admin',
                                f.filename))
            adm.image = f.filename
            db.session.commit()
        return render_template('dashboard/admin/profile_adm.html', adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/adm_promotion", methods=['GET', 'POST'])
def adm_promotion():
    if ('admin' in session):
        adm = admin.query.first()
        review = Contact.query.all()
        if request.method == "POST":
            user = user_login.query.all()
            name = request.form.get('name')
            subject = request.form.get('sub')
            msg = request.form.get('msg')
            image = request.form.get('img')
            massage = "Thankyou for joining to eshopper family."
            massage1 = "We have very attactive offfers do not forget to check offers."

            for user in user:
                mail.send_message(subject,
                                  sender='Noreplyeshopper.com',
                                  recipients=[user.email],
                                  body= name + "\n" + msg + "\n" + massage + "\n" + massage1
                                  )
        return render_template('dashboard/admin/advetisement.html',adm=adm,review=review)
    else:
        return redirect(url_for('dashboard.admin_login'))


@admin_dash.route("/review_msg1/<int:sno>", methods=['GET', 'POST'])
def view_review1(sno):
    if 'admin' in session:
        adm = admin.query.first()
        rev = Contact.query.filter_by(sno=sno).first()
        if request.method == 'POST':
            ans = str(request.form.get('ans'))
            msg1 = "Eshopper_admin here"
            msg2 = "ThankYou for giving feedback"
            msg3 = "I hope You got the solution for your problems if not then You can query your problem to this mail."
            msg4 = "ThankYou"
            subject = "feedback"
            mail.send_message(subject,
                              sender='Noreplyeshopper.com',
                              recipients=[rev.email],
                              body= msg1 + "\n" + msg2 + "\n" + ans + "\n" + msg3 + "\n" + msg4
                              )
            return redirect("/admin")
        return render_template('dashboard/admin/adm_review.html',rev=rev,adm=adm)

@admin_dash.route("/review_msg/<int:sno>", methods=['GET', 'POST'])
def view_review(sno):
    if 'admin' in session:
        adm = admin.query.first()
        rev = Contact.query.filter_by(sno=sno).first()
        if request.method == 'POST':
            ans = str(request.form.get('ans'))
            msg = EmailMessage()
            msg['Subject'] = 'Feedback from admin'
            msg['From'] = 'Eshopper@gmail.com'
            msg['To'] = rev.email

            msg.set_content('This is a plain text email')

            msg.add_alternative("""\
            <!DOCTYPE html>
            <html>
                <body>
                    <h1 style="color:SlateGray;">This is an HTML Email!</h1>
                    <img src ="f:/PycharmProjects/flask-eshopper/eshopper/eshopper/static/dashboard/vendors/images/banner-img.png" alt="img">
                </body>
            </html>
            """, subtype='html')

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('rionalphonso24@gmail.com', 'rion2411')
                smtp.send_message(msg)
            return redirect("/admin")
        return render_template('dashboard/admin/adm_review.html', rev=rev, adm=adm)