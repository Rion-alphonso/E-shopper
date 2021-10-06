from flask import (render_template, request, session,
                   redirect, url_for, flash, Blueprint, make_response)
import math
from eshopper.products.modules import product
from eshopper.user.modules import user_login
from eshopper.cart1.modules import Cart
from datetime import date
from eshopper.purchase.modules import purchase, temp_purchase, payment_details,buynow
from eshopper import app, db, bcrypt, params
import pdfkit

buy = Blueprint('buy', __name__)
path_wkthmltopdf = b'C:\\Program Files\\wkhtmltopdf\\bin\wkhtmltopdf.exe'
config = pdfkit.configuration(wkhtmltopdf=path_wkthmltopdf)


# for individual item
@buy.route("/checkout1", methods=['GET', 'POST'])
def add_address():
    global grand_total
    buy_user = user_login.query.filter_by(email=session['user']).first()
    cart_pro1 = Cart.query.filter_by(user=session['user']).all()
    total1 = 0
    tax = 0
    for cart2 in cart_pro1:
        int(cart2.total)
        total1 = total1 + cart2.total
        grand_total = math.floor(total1 + 40.00 + cart2.totaltax + cart2.profit)
        tax = math.floor(tax + cart2.totaltax + cart2.profit)
    if ('user' in session):
        if request.method == 'POST':
            temp_purchase.query.delete()
            db.session.commit()
            cart_pro = Cart.query.filter_by(user=session['user']).all()
            for cart_pro in cart_pro:
                productid = cart_pro.productid
                productname = cart_pro.productname
                productprice = cart_pro.productprice
                categoryname = cart_pro.categoryname
                image = cart_pro.image
                brand = cart_pro.brand
                discount = cart_pro.discount
                totaltax = cart_pro.totaltax
                total = cart_pro.total
                status = cart_pro.status
                quantity = cart_pro.quantity
                firstname = request.form.get('firstname')
                lastname = request.form.get('lastname')
                mobile = request.form.get('phone')
                address = request.form.get('address')
                city = request.form.get('city')
                pincode = request.form.get('pincode')
                landmark = request.form.get('landmark')
                state = request.form.get('state')
                country = request.form.get('country')
                houseno = request.form.get('houseno')
                profit = cart_pro.profit
                profit_per = cart_pro.profit_per
                user_info = temp_purchase(productid=productid, firstname=firstname, lastname=lastname,
                                          address=address, user=session['user'], phone=mobile, discount=discount,
                                          pincode=pincode, city=city, landmark=landmark, houseno=houseno, state=state,
                                          country=country, productname=productname, productprice=productprice,
                                          categoryname=categoryname, quantity=quantity, image=image, brand=brand,
                                          totaltax=totaltax, total=total, status=status, profit=profit,
                                          profit_per=profit_per,seller="Pai Electronics ")
                db.session.add(user_info)
                db.session.commit()
            return redirect('/checkout2')
        return render_template('shop-checkout1.html', buy_user=buy_user, total1=total1, tax=tax,
                               grand_total=grand_total, shipping="40")
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/checkout2", methods=['GET', 'POST'])
def delivery_methods():
    if ('user' in session):
        global grand_total
        buy_user = user_login.query.filter_by(email=session['user']).first()
        cart_pro1 = Cart.query.filter_by(user=session['user']).all()
        total1 = 0
        tax = 0
        for cart2 in cart_pro1:
            int(cart2.total)
            total1 = total1 + cart2.total
            grand_total = math.floor(total1 + 40.00 + cart2.totaltax + cart2.profit)
            tax = math.floor(tax + cart2.totaltax + cart2.profit)
        if request.method == 'POST':
            buy = temp_purchase.query.filter_by(user=session['user']).all()
            for pur_pro in buy:
                option = request.form['delivery']
                if option == 'normal':
                    pur_pro.delivery_charges = 40.00
                elif option == 'fast':
                    pur_pro.delivery_charges = 100.00
                else:
                    pur_pro.delivery_charges = 200.00

                pur_pro.delivery_method = option
                pur_pro.total = pur_pro.delivery_charges + pur_pro.total
                db.session.commit()
            return redirect("/checkout3")
        return render_template('shop-checkout2.html', buy_user=buy_user, total1=total1, tax=tax,
                               grand_total=grand_total, shipping="40")
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/checkout3", methods=['GET', 'POST'])
def payment():
    if ('user' in session):
        global grand_total
        buy_user = user_login.query.filter_by(email=session['user']).first()
        cart_pro1 = Cart.query.filter_by(user=session['user']).all()
        total1 = 0
        tax = 0
        for cart2 in cart_pro1:
            int(cart2.total)
            total1 = total1 + cart2.total
            grand_total = math.floor(total1 + 40.00 + cart2.totaltax + cart2.profit)
            tax = math.floor(tax + cart2.totaltax + cart2.profit)
        if request.method == 'POST':
            buy = temp_purchase.query.filter_by(user=session['user']).all()
            option = request.form['payment']
            if option == 'creditcard':
                return redirect("/checkout_credit")
            elif option == 'debitcard':
                return redirect("/checkout_debit")
            elif option == 'netbanking':
                return redirect("/checkout_bank")
            else:
                return redirect("/checkout_upi")
        return render_template('shop-checkout3.html', buy_user=buy_user, total1=total1, tax=tax,
                               grand_total=grand_total, shipping="40")
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/checkout_credit", methods=['GET', 'POST'])
def payment1():
    if ('user' in session):
        global grand_total
        buy_user = user_login.query.filter_by(email=session['user']).first()
        cart_pro1 = Cart.query.filter_by(user=session['user']).all()
        total1 = 0
        tax = 0
        for cart2 in cart_pro1:
            int(cart2.total)
            total1 = total1 + cart2.total
            grand_total = total1 + 40.00 + cart2.totaltax + cart2.profit
            tax = tax + cart2.totaltax + cart2.profit
        buy_user = temp_purchase.query.filter_by(user=session['user']).all()
        if request.method == 'POST':
            name = request.form.get('cardname')
            cardno = request.form.get('cardnumber')
            e_month = request.form.get('month')
            e_year = request.form.get('year')
            cvv = request.form.get('cvv')
            payment_add = payment_details.query.filter_by(user=session['user']).all()
            if payment_add:
                payment_add.cr_cardname = name
                payment_add.cr_cardnumber = cardno
                payment_add.cr_month = e_month
                payment_add.cr_year = e_year
                payment_add.cr_cvv = cvv
                db.session.commit()
            else:
                add_pay = payment_details(cr_cardname=name, cr_cardnumber=cardno, user=session['user'],
                                              cr_month=e_month,
                                              cr_year=e_year, cr_cvv=cvv)
                db.session.add(add_pay)
                db.session.commit()
                return redirect("/checkout4")
        return render_template('shop-checkout_creditcard.html', buy_user=buy_user)
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/checkout_debit", methods=['GET', 'POST'])
def payment2():
    if request.method == 'POST':
        name1 = request.form.get('cardname_dr')
        cardno1 = request.form.get('cardnumber_dr')
        e_month1 = request.form.get('month_dr')
        e_year1 = request.form.get('year_dr')
        cvv1 = request.form.get('cvv_dr')
        payment_add = payment_details.query.filter_by(user=session['user']).first()

        if payment_add:
            payment_add.dr_cardname = name1
            payment_add.dr_cardnumber = cardno1
            payment_add.dr_month = e_month1
            payment_add.dr_year = e_year1
            payment_add.dr_cvv = cvv1
            db.session.commit()
            return redirect("/checkout4")
        else:
            add_pay = payment_details(cr_cardname=name1, cr_cardnumber=cardno1, user=session['user'],
                                          cr_month=e_month1,
                                          cr_year=e_year1, cr_cvv=cvv1)
            db.session.add(add_pay)
            db.session.commit()
            return redirect("/checkout4")
    return render_template('shop-checkout_debitcard.html')


@buy.route("/checkout_upi", methods=['GET', 'POST'])
def payment3():
    if ('user' in session):
        buy_user = temp_purchase.query.filter_by(user=session['user']).all()
        if request.method == 'POST':
            upi_id = request.form.get('upi_id')
            payment_add = payment_details.query.filter_by(user=session['user']).first()

            if payment_add:
                payment_add.upi_id = upi_id
                db.session.commit()
                return redirect("/checkout4")
        return render_template('shop-checkout_upi.html', buy_user=buy_user)
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/checkout_bank", methods=['GET', 'POST'])
def payment4():
    if ('user' in session):
        buy_user = temp_purchase.query.filter_by(user=session['user']).all()
        if request.method == 'POST':
            acc_hol_name = request.form.get('account_holder_name')
            acc_num = request.form.get('account_number')
            ifsc = request.form.get('ifsc_code')
            bank = request.form.get('bank')
            payment_add = payment_details.query.filter_by(user=session['user']).first()
            if payment_add:
                payment_add.acc_hol_name = acc_hol_name
                payment_add.acc_num = acc_num
                payment_add.ifsc_code = ifsc
                payment_add.bank = bank
                db.session.commit()
            else:
                add_pay = payment_details(acc_hol_name=acc_hol_name, acc_num=acc_num, user=session['user'],
                                          ifsc_code=ifsc,
                                          bank=bank)
                db.session.add(add_pay)
                db.session.commit()
            return redirect("/checkout4")
        return render_template('shop-checkout_bank.html', buy_user=buy_user)
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/checkout4", methods=['GET', 'POST'])
def view_buy4():
    if ('user' in session):
        global grand_total
        buy_user = user_login.query.filter_by(email=session['user']).first()
        cart_pro1 = Cart.query.filter_by(user=session['user']).all()
        buy_user = temp_purchase.query.filter_by(user=session['user']).all()
        total1 = 0
        tax = 0

        for cart2 in cart_pro1:
            int(cart2.total)
            total1 = total1 + cart2.total
            grand_total = math.floor(total1 + 40.00 + cart2.totaltax + cart2.profit)
            tax = math.floor(tax + cart2.totaltax + cart2.profit)
        buy = temp_purchase.query.filter_by(user=session['user']).all()
        if request.method == "POST":
            buy_user = temp_purchase.query.filter_by(user=session['user']).all()
            buy = temp_purchase.query.filter_by(user=session['user']).all()
            for pur_pro in buy:
                pur_pro.success = "true"
                db.session.commit()
            for buy_user in buy_user:
                productid = buy_user.productid
                productname = buy_user.productname
                productprice = buy_user.productprice
                categoryname = buy_user.categoryname
                image = buy_user.image
                brand = buy_user.brand
                discount = buy_user.discount
                totaltax = buy_user.totaltax
                total = buy_user.total
                status = buy_user.status
                firstname = buy_user.firstname
                lastname = buy_user.lastname
                mobile = buy_user.phone
                address = buy_user.address
                city = buy_user.city
                pincode = buy_user.pincode
                landmark = buy_user.landmark
                state = buy_user.state
                country = buy_user.country
                houseno = buy_user.houseno
                delivery_method = buy_user.delivery_method
                delivery_charges = buy_user.delivery_charges
                success = buy_user.success
                user_info = purchase(productid=productid, firstname=firstname, lastname=lastname,address=address,
                                     phone=mobile, user=session['user'], image=image,quantity=buy_user.quantity,
                                     pincode=pincode, city=city, landmark=landmark, houseno=houseno, state=state,
                                     country=country, productname=productname, productprice=productprice,
                                     categoryname=categoryname, brand=brand, profit_per=buy_user.profit_per,
                                     discount=discount, delivery_method=delivery_method, totaltax=totaltax,
                                     total=total, date=date.today(), status="placed order", success=success,
                                     delivery_charges=delivery_charges, profit=buy_user.profit,seller="Pai Electronics")
                db.session.add(user_info)
                db.session.commit()

            Cart.query.delete()
            db.session.commit()
            return redirect('/processing')
        return render_template('shop-checkout4.html', buy=buy, buy_user=buy_user, total1=total1, tax=tax,
                               grand_total=grand_total, shipping="40")
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/processing", methods=['GET', 'POST'])
def processing():
    if ('user' in session):
        return render_template('processing.html', buy=buy)


@buy.route("/paymentsucess", methods=['GET', 'POST'])
def paymentsucess():
    if ('user' in session):
        return render_template('payment.html')


@buy.route("/invoice", methods=['GET', 'POST'])
def invoice():
    if ('user' in session):
        buy = temp_purchase.query.all()
        total = 0
        tax = 0
        price = 0
        if buy :
            for buy in buy:
                price = buy.productprice + price
                total = buy.total + total
                tax = buy.totaltax + tax

        return render_template('invoice.html', buy=buy,total=total,tax=tax,price=price)


@buy.route("/invoice_send", methods=['GET', 'POST'])
def invoice_send():
    if ('user' in session):
        buy = purchase.query.filter_by(user=session['user']).all()
        rendered = render_template('invoice.html', buy=buy)
        pdf = pdfkit.from_string(rendered, False)
        response = make_response(pdf)
        response.headers['Content-Type'] = 'application/pdf'
        response.headers['Content-Disposition'] = 'attachment; filename=invoice.pdf'
        return response


@buy.route("/purchase/<int:product11>")
def buy1(product11):
    if ('user' in session):

        cart_data = product.query.filter_by(productid=product11).first()
        cart1 = purchase(productid=cart_data.productid, user=session['user'], productname=cart_data.productname,
                         productprice=cart_data.productprice, categoryname=cart_data.categoryname,
                         image=cart_data.image, brand=cart_data.brand, stock=cart_data.stock,
                         discount=cart_data.discount, status=cart_data.status, totaltax=cart_data.costaftertax,
                         total=cart_data.total)
        db.session.add(cart1)
        db.session.commit()
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        redirect(url_for("user.login"))
    return redirect(url_for("home.home1"))


@buy.route("/delete_pur_item/<int:sno>")
def delete_pur_item(sno):
    if ('user' in session):
        delete = purchase.query.filter_by(user=session['user'], sno=sno).first()
        db.session.delete(delete)
        db.session.commit()
    return redirect('/cart1')


@buy.route("/myorder/<int:sno>")
def myorder(sno):
    if ('user' in session):
        myorder = purchase.query.filter_by(user=session['user'], productid=sno).first()
        return render_template('my order.html', myorder=myorder)


@buy.route("/delete_order/<int:sno>")
def delete_order(sno):
    if ('user' in session):
        myorder = purchase.query.filter_by(user=session['user'], sno=sno).first()
        db.session.delete(myorder)
        db.session.commit()
        return redirect("/myorder1")



@buy.route("/myorder1")
def myorder1():
    if ('user' in session):
        myorder = purchase.query.filter_by(user=session['user']).order_by(purchase.sno.desc())
        return render_template('myorders.html', myorder=myorder)



@buy.route("/cancel_order/<int:sno>")
def cancel_order(sno):
    if ('user' in session):
        myorder = purchase.query.filter_by(user=session['user'], sno=sno).first()
        db.session.delete(myorder)
        db.session.commit()
        return redirect("/myorder1")



@buy.route("/cancel_order_req/<int:sno>")
def cancel_order_req(sno):
    if ('user' in session):
        myorder = purchase.query.filter_by(user=session['user'], sno=sno).first()
        myorder.status = "order delivered"
        db.session.commit()
        return redirect("/myorder1")



@buy.route("/buynow/<int:sno>")
def buymain(sno):
    if ('user' in session):
        product1 = product.query.filter_by(productid=sno).first()
        buynow.query.delete()
        buy1 = buynow(productid=product1.productid, user=session['user'], productname=product1.productname,
                   productprice=product1.productprice, total=product1.total + product1.gst)
        db.session.add(buy1)
        db.session.commit()
        return redirect('/checkbuy1')


@buy.route("/checkbuy1", methods=['GET', 'POST'])
def buy_address():
    global grand_total
    buy_user = user_login.query.filter_by(email=session['user']).first()
    buy1 = buynow.query.first()
    buy_user1 = product.query.filter_by(productid=buy1.productid).first()
    total1 = 0
    tax = 0
    int(buy_user1.total)
    total1 = total1 + buy_user1.total
    grand_total = math.floor(total1 + 40.00 + buy_user1.gst + buy_user1.profit)
    tax = tax + buy_user1.gst + buy_user1.profit
    if ('user' in session):
        if request.method == 'POST':
            temp_purchase.query.delete()
            db.session.commit()
            productid = buy_user1.productid
            productname = buy_user1.productname
            productprice = buy_user1.productprice
            categoryname = buy_user1.categoryname
            image = buy_user1.image
            brand = buy_user1.brand
            discount = buy_user1.discount
            totaltax = buy_user1.gst
            total = buy_user1.total
            status = buy_user1.status
            quantity = "1"
            firstname = request.form.get('firstname')
            lastname = request.form.get('lastname')
            mobile = request.form.get('phone')
            address = request.form.get('address')
            city = request.form.get('city')
            pincode = request.form.get('pincode')
            landmark = request.form.get('landmark')
            state = request.form.get('state')
            country = request.form.get('country')
            houseno = request.form.get('houseno')
            profit = buy_user1.profit
            profit_per = buy_user1.profit_per
            user_info = temp_purchase(productid=productid, firstname=firstname, lastname=lastname,
                                          address=address, user=session['user'], phone=mobile, discount=discount,
                                          pincode=pincode, city=city, landmark=landmark, houseno=houseno, state=state,
                                          country=country, productname=productname, productprice=productprice,
                                          categoryname=categoryname, quantity=quantity, image=image, brand=brand,
                                          totaltax=totaltax, total=total, status=status, profit=profit,
                                          profit_per=profit_per,seller="Pai Electronics")
            db.session.add(user_info)
            db.session.commit()
            return redirect('/checkout2')
        return render_template('shop-checkout1.html', buy_user=buy_user, total1=total1, tax=tax,
                               grand_total=grand_total, shipping="40")
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@buy.route("/return_order/<int:sno>")
def return_order(sno):
    if ('user' in session):
        myorder = purchase.query.filter_by(sno=sno).first()
        myorder.status = "Requested for Refund"
        db.session.commit()
        return redirect('/myorder1')

