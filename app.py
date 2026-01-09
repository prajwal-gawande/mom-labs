# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "momlabs-secret"

# Database (local now, AWS RDS later)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://admin:12345678@database-1.cul8akeggpvf.us-east-1.rds.amazonaws.com/momlabs'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ================= MODELS =================

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mobile = db.Column(db.String(15), unique=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    email = db.Column(db.String(100))

class Package(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    price = db.Column(db.Integer)
    description = db.Column(db.String(200))

class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer)
    package_id = db.Column(db.Integer)

# ================= ROUTES =================

@app.route("/")
def home():
    packages = Package.query.all()
    return render_template("index.html", packages=packages)

@app.route("/login", methods=["POST"])
def login():
    mobile = request.form["mobile"]
    user = User.query.filter_by(mobile=mobile).first()
    if not user:
        user = User(mobile=mobile)
        db.session.add(user)
        db.session.commit()
    session["user_id"] = user.id
    return redirect("/profile")

@app.route("/profile", methods=["GET", "POST"])
def profile():
    user = User.query.get(session["user_id"])
    if request.method == "POST":
        user.name = request.form["name"]
        user.age = request.form["age"]
        user.email = request.form["email"]
        db.session.commit()
        return redirect("/")
    return render_template("profile.html", user=user)

@app.route("/add-to-cart/<int:id>")
def add_to_cart(id):
    cart = Cart(user_id=session["user_id"], package_id=id)
    db.session.add(cart)
    db.session.commit()
    return redirect("/cart")

@app.route("/cart")
def cart():
    items = Cart.query.filter_by(user_id=session["user_id"]).all()
    return render_template("cart.html", items=items)

if __name__ == "__main__":
    app.run(debug=True)

