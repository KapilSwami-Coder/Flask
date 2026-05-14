from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("home.html")


@app.route("/submit",methods=["POST"])
def submit():
    username = request.form.get("username")
    password = request.form.get("password")
    
    data = {
        'admin':'4321',
        'kapil':'123',
        'sabir' : '1@1'
    }
    
    if username in data and password == data[username]:
        return render_template("welcome.html",name = username)
    else :
        return "invaild credentials"