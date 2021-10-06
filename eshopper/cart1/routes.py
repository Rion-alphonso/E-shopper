from flask import render_template, request, session, redirect, url_for, flash, Blueprint
from eshopper.products.modules import product
from eshopper.cart1.modules import Cart
from eshopper import app, db, bcrypt, params
import math
from eshopper import home

cart = Blueprint('cart', __name__)


# for individual item
@cart.route("/cart1", methods=['GET', 'POST'])
def view_cart():
    if ('user' in session):
        cart1 = Cart.query.filter_by(user=session['user']).all()
        if cart1:
            if request.method == 'POST':
                search_string1 = request.form.get('search')
                session['search'] = search_string1
                return redirect("/search")
            cart1 = Cart.query.filter_by(user=session['user']).all()
            cart2 = Cart.query.filter_by(user=session['user']).all()
            total1 = 0
            quntity_total = 0
            grand_total = 0
            total_tax = 0
            sup_total = 0
            total = 0
            for cart2 in cart2:
                int(cart2.total)

                quntity_total = math.floor(cart2.productprice * cart2.quantity)
                sup_total = math.floor(sup_total + cart2.productprice * cart2.quantity)
                grand_total = math.floor(sup_total + 40 + cart2.totaltax + cart2.profit)

                total_tax = math.floor(total_tax + cart2.totaltax)
            db.session.commit()

            return render_template('cart1.html', cart1=cart1, total1=total1, grand_total=grand_total,
                               quntity_total=quntity_total, total_tax=total_tax,sup_total=sup_total)
        else:
            flash('No items Exists in cart add items to cart first!', 'danger')
            return redirect("/home")
    else:
        flash('User is not logged in, Please login before adding items to wishlist', 'danger')
        return redirect(url_for("user.login"))


@cart.route("/cart/<int:product11>")
def add_to_cart(product11):
    if ('user' in session):
        cart_data = product.query.filter_by(productid=product11).first()
        cart = Cart.query.filter_by(user=session['user'], productid=product11).first()

        if cart:
            if cart.quantity + 1 > cart_data.stock:
                cart.quantity = cart.quantity
                db.session.commit()
                flash('sorry stock is empty', 'danger')
            else:
                cart.quantity = cart.quantity + 1
                cart.total = cart.total + cart.productprice
                db.session.commit()
                flash('Item as been added to cart', 'success')
        else:
            cart1 = Cart(productid=cart_data.productid, user=session['user'], quantity=1, productname=cart_data.productname,
                        productprice=cart_data.productprice, categoryname=cart_data.categoryname, image=cart_data.image,
                        brand=cart_data.brand, stock=cart_data.stock, discount=cart_data.discount, status=cart_data.status,
                        totaltax=cart_data.gst, total=cart_data.total, profit=cart_data.profit, profit_per=cart_data.profit_per)
            db.session.add(cart1)
            db.session.commit()
            flash('Item is added to cart', 'success')

    else:
        flash('User is not logged in, Please login before adding items to cart', 'danger')
        return redirect(url_for("user.login"))
    return redirect("/home")


@cart.route("/cart_wish/<int:product11>")
def add_to_cart1(product11):
    if ('user' in session):
        cart_data = product.query.filter_by(productid=product11).first()
        cart = Cart.query.filter_by(user=session['user'], productid=product11).first()

        if cart:
            if cart.quantity + 1 > cart_data.stock:
                cart.quantity = cart.quantity
                db.session.commit()
                flash('sorry stock is empty', 'danger')
            else:
                cart.quantity = cart.quantity + 1
                cart.total = cart.total + cart.productprice
                db.session.commit()
                flash('Item as been added to cart', 'success')
        else:
            cart1 = Cart(productid=cart_data.productid, user=session['user'], quantity=1, productname=cart_data.productname,
                        productprice=cart_data.productprice, categoryname=cart_data.categoryname, image=cart_data.image,
                        brand=cart_data.brand, stock=cart_data.stock, discount=cart_data.discount, status=cart_data.status,
                        totaltax=cart_data.gst, total=cart_data.total, profit=cart_data.profit, profit_per=cart_data.profit_per)
            db.session.add(cart1)
            db.session.commit()
            flash('Item is added to cart', 'success')

    else:
        flash('User is not logged in, Please login before adding items to cart', 'danger')
        return redirect(url_for("user.login"))
    return redirect("/wishlist1")

@cart.route("/cart_pro/<int:product11>")
def add_to_cart2(product11):
    if ('user' in session):
        cart_data = product.query.filter_by(productid=product11).first()
        cart = Cart.query.filter_by(user=session['user'], productid=product11).first()

        if cart:
            if cart.quantity + 1 > cart_data.stock:
                cart.quantity = cart.quantity
                db.session.commit()
                flash('sorry stock is empty', 'danger')
            else:
                cart.quantity = cart.quantity + 1
                cart.total = cart.total + cart.productprice
                db.session.commit()
                flash('Item as been added to cart', 'success')
        else:
            cart1 = Cart(productid=cart_data.productid, user=session['user'], quantity=1, productname=cart_data.productname,
                        productprice=cart_data.productprice, categoryname=cart_data.categoryname, image=cart_data.image,
                        brand=cart_data.brand, stock=cart_data.stock, discount=cart_data.discount, status=cart_data.status,
                        totaltax=cart_data.gst, total=cart_data.total, profit=cart_data.profit, profit_per=cart_data.profit_per)
            db.session.add(cart1)
            db.session.commit()
            flash('Item is added to cart', 'success')

    else:
        flash('User is not logged in, Please login before adding items to cart', 'danger')
        return redirect(url_for("user.login"))
    return redirect("/cart1")


@cart.route("/delete/<int:sno>")
def delete_cart_item(sno):
    if ('user' in session):
        delete = Cart.query.filter_by(user=session['user'], sno=sno).first()
        db.session.delete(delete)
        db.session.commit()
        flash('Item has been removed from the cart', 'danger')
    return redirect('/cart1')


@cart.route("/inc/<int:productid>", methods=['GET', 'POST'])
def quantity_inc(productid):
    if ('user' in session):
        if request.method == "GET":
            qunty = request.form.get('quantity')
            inc = Cart.query.filter_by(productid=productid,user=session['user']).first()
            if inc.quantity >= inc.stock:
                inc.quantity = inc.quantity
                db.session.commit()
                flash('Out of Stock!','danger')
            else:
                inc.quantity = inc.quantity + 1
                inc.total = inc.quantity * inc.productprice
                db.session.commit()
                flash('Items Quantity has been increased', 'success')
    return redirect('/cart1')


@cart.route("/dec/<int:productid>", methods=['GET', 'POST'])
def quantity_dec(productid):
    if ('user' in session):
        if request.method == "GET":
            inc = Cart.query.filter_by(productid=productid,user=session['user']).first()
            if inc.quantity - 1 == 0:
                inc.quantity = inc.quantity
                db.session.commit()
                flash('Something went wrong!', 'danger')
            else:
                inc.quantity = inc.quantity - 1
                inc.total = inc.quantity * inc.productprice
                db.session.commit()
                flash('Items Quantity has been decreased.', 'success')
    return redirect('/cart1')
