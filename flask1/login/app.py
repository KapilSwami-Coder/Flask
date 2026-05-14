# from flask import Flask,request

# app = Flask(__name__)

# @app.route("/")

# def home():
#     return "hello user"

# @app.route("/about")
# def about():
#     return "this is about page"

# @app.route("/contact")
# def contact():
#     return "this is contact page"



# @app.route("/submit",methods=["GET","POST"])
# def submit():
#     if request.method == "POST":
#         return "You send data!"
#     else:
#         return "You are only viewing the form"




#Login Page


# from flask import Flask,request,url_for,session,Response,redirect

# app = Flask(__name__)
# app.secret_key = "pass_word"
# #homepage for login

# @app.route("/",methods=["GET","POST"])
# def login():
#     if request.method == "POST":
#         username = request.form.get("username")
#         password = request.form.get("password")
        
#         if username == "admin" and password == "123":
#             session["user"] = username #store in session
#             return redirect(url_for("welcome"))
#         else:
#             return Response("In-vaild credentials. Try again", mimetype="text/plain")
        
#     return '''
#          <h2>Login page </h2>
#          <form method="POST">
#          Username: <input type="text" name="username"><br>
#          Password: <input type="text" name="password"><br>
#          <input type="submit" value="Login">
#          </form>
#  '''   
 
 
# @app.route("/welcome")
# def welcome():
#      if "user" in session:
#          return f'''
#          <h2>welcome, {session["user"]}!</h2>
#          <a href={url_for('logout')}>Logout</a>
#      '''
#      return redirect(url_for("login"))
 
# #logout route
# @app.route("/logout") 
# def logout():
#     session.pop("user",None)
#     return redirect(url_for("login"))




 
 
from flask import Flask,redirect, Response,url_for,request,session

app = Flask(__name__)
app.secret_key = "pass_word"

@app.route("/",methods=["GET","POST"])
def login():
    if request.method == "POST":     
        username = request.form.get("username")
        password = request.form.get("password")
        
        if username == "admin" and password == "123":
            session["user"] = username 
            return redirect(url_for("welcome"))
        else:
            return Response ("unvaild username and password", mimetype="text/plain")
        
    return '''
            
            <form method="POST">
            username : <input type="username" name="username">
            password : <input type="password" name="password">
            <input type="submit" value="Login">
            </form>
 '''
     
@app.route("/welcome")          
def welcome():
    if "user" in session:
         return f'''
         <h2> hello </h2>
        <a href={url_for('logout')}>Logout</a>
     '''
    return redirect(url_for("login"))

@app.route("/logout")       
def logout():
    session.pop("user",None)
    return redirect(url_for("login"))