from flask import Flask, render_template, request, redirect, url_for, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secretkey"

# 🔥 XAMPP MySQL Configuration 🔥
app.config['SQLALCHEMY_DATABASE_URI'] = \
'mysql+pymysql://root:@localhost:3306/flaskdb'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# User Table
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)

# Create Tables
with app.app_context():
    # pass
    db.create_all()

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        hashed_password = generate_password_hash(request.form["password"])

        user = User(
            username=request.form["username"],
            email=request.form["email"],
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()
        return redirect(url_for("login"))

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = User.query.filter_by(email=request.form["email"]).first()

        if user and check_password_hash(user.password, request.form["password"]):
            session["user_id"] = user.id
            return redirect(url_for("dashboard"))
 
        return "Invalid Credentials"

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    user = User.query.get(session["user_id"]) 
    return render_template("dashboard.html", user=user)

@app.route("/update", methods=["POST"])
def update():
    if "user_id" not in session:
        return jsonify({"message": "Unauthorized"}), 401

    user = User.query.get(session["user_id"])
    data = request.json
    user.username = data["username"]
    db.session.commit()

    return jsonify({"message": "Updated Successfully"})

@app.route("/logout")
def logout():
    session.clear()
    
    return redirect(url_for("login"))

if __name__ == "__main__":
    print("App is starting...")
    app.run(debug=True)