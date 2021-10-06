from flask import render_template, request, session, redirect, Blueprint
from eshopper import db
from eshopper.user.modules import user_login
from eshopper.home.modules import search
from eshopper.products.modules import product, Offers

home = Blueprint('home', __name__)

@home.route("/")
@home.route("/home", methods=['GET', 'POST'])
def home1():
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    product_pro = product.query.filter_by().all()[0:6]
    brand = product.query.filter_by(brand="samsung").all()[0:6]
    wired_earphone = product.query.filter_by(categoryname="wired_earphone").all()[0:6]
    laptop = product.query.filter_by(categoryname="laptop").all()[0:6]
    mobile = product.query.filter_by(categoryname="mobilephones").all()[0:6]
    tv = product.query.filter_by(categoryname="tv").all()[0:6]
    Watch = product.query.filter_by(categoryname="Watch").all()[0:6]
    mixer = product.query.filter_by(categoryname="mixer").all()[0:6]
    washing = product.query.filter_by(categoryname="washingmachine").all()[0:6]
    offers = Offers.query.all()[0:6]
    try:
        loginn = user_login.query.filter_by(email=session['user']).first()
        if 'user' in session:
            name = loginn.firstname
    except:
        name = ""

    return render_template('index.html', product=product_pro, brand=brand, mobile=mobile, wired_earphone=wired_earphone
                           , laptop=laptop, washing=washing, tv=tv, name=name, Watch=Watch, mixer=mixer, offers=offers)


@home.route("/search", methods=['GET', 'POST'])
def searchbar():
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")

    brand_search = product.query.filter_by(brand=session['search']).all()
    brand_search1 = product.query.filter_by(categoryname=session['search']).all()
    brand_search2 = product.query.filter_by(productid=session['search']).all()
    brand_search3 = product.query.filter_by(productname=session['search']).all()

    if brand_search:
        return render_template('searchbar.html', brand_search=brand_search)
    elif brand_search1:
        return render_template('searchbar.html', brand_search=brand_search1)
    elif brand_search2:
        return render_template('searchbar.html', brand_search=brand_search2)
    elif brand_search3:
        return render_template('searchbar.html', brand_search=brand_search3)
    else:
        return render_template('404.html', brand_search=brand_search)



@home.route("/about", methods=['GET', 'POST'])
def about():
    return render_template('about_page.html')