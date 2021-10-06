from flask import  render_template, request, session, redirect, url_for,flash,Blueprint
from eshopper import db
from datetime import datetime
from eshopper.products.modules import product,review,Offers
from eshopper.user.modules import user_login
from eshopper.dashborad.modules import seller
products = Blueprint('products', __name__)


# for individual item
@products.route("/productname/<string:product11>", methods=['GET','POST'])
def post_route(product11):
    try:
        int (product11)
        product1 = product.query.filter_by(productid=product11).first()
        recommand = product.query.all()[5:8]
        recommand2 = product.query.all()[5:8]
        user = user_login.query.filter_by(email=session['user']).first()
        review1 = review.query.filter_by(product_id=product11).all()[0:6]
        date = datetime.date(datetime.now())
        time = datetime.time(datetime.now())
        if product1:

            if request.method == "POST":
                firstname =request.form.get('firstname')
                email = request.form.get('email')
                review_text = request.form.get('review')
                date = datetime.date(datetime.now())
                add_review = review(product_id=product11, firstname=firstname, email=email,
                                                  review=review_text,image=user.image,date=date)
                db.session.add(add_review)
                db.session.commit()
            if product1.stock == 0:
                product1.status = 'Out Of Stock'
                db.session.commit()
            else:
                product1.status = 'In stock'
                db.session.commit()

            return render_template('product-details.html', product1=product1,recommend=recommand,recommend2=recommand2,
                                   review1=review1,date=date,user=user,time=time)
        else:
            flash("User is not logged in! please loggin for viewing product details")
            return redirect("/login")
    except:
        flash("User is not logged in! please loggin for viewing product details","danger0")
        return redirect("/login")

# for sub brand item like samsung/mobilephones
@products.route("/productbrand/<string:brands>/<string:item>", methods=['GET'])
def sub_products(brands,item):
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    page = request.args.get('page', 1, type=int)
    get_subproduct = product.query.filter_by(brand=brands).first()
    get_subproduct1 = product.query.filter_by(categoryname=item).first()
    brandname = product.query.filter_by(brand=brands,categoryname=item).paginate(page=page, per_page=9)
    return render_template('productpage-probrand.html', brandname=brandname, get_subproduct=get_subproduct, get_subproduct1=get_subproduct1)


@products.route("/productbrand/<string:item>", methods=['GET'])
def pro_brand(item):
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    page = request.args.get('page', 1, type=int)
    get_brand = product.query.filter_by(brand=item).first()
    brandname1 = product.query.filter_by(brand=item).paginate(page=page, per_page=9)
    return render_template('productpage-brand1.html', brandname1=brandname1,get_brand=get_brand)


@products.route("/productcategory/<string:item>", methods=['GET'])
def pro_category(item):
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    page = request.args.get('page', 1, type=int)
    get_categoryname = product.query.filter_by(categoryname=item).first()
    brandcategory = product.query.filter_by(categoryname=item).paginate(page=page, per_page=9)
    return render_template('productpage-category.html', brandcategory=brandcategory,get_categoryname=get_categoryname)


@products.route("/productpage")
def productpage():
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    page = request.args.get('page', 1, type=int)
    product_pro = product.query.filter_by().paginate(page=page, per_page=9)
    try:
        loginn = user_login.query.filter_by(email=session['user']).first()
        if 'user' in session:
            name=loginn.firstname
    except:
        name=""
    return render_template('productpage.html', product=product_pro)

@products.route("/offerpage")
def offerpage():
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    page = request.args.get('page', 1, type=int)
    product_pro = Offers.query.filter_by().paginate(page=page, per_page=9)
    try:
        loginn = user_login.query.filter_by(email=session['user']).first()
        if 'user' in session:
            name=loginn.firstname
    except:
        name=""
    return render_template('offerpage.html', product=product_pro)


# for individual item
@products.route("/wishlist/<string:product11>", methods=['GET'])
def wishlist(product11):
    if request.method == 'POST':
        search_string1 = request.form.get('search')
        session['search'] = search_string1
        return redirect("/search")
    int (product11)
    page = request.args.get('page', 1, type=int)
    product1 = product.query.filter_by(productid=product11).first()
    return render_template('product-details.html', product1=product1)