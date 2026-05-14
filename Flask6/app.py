from flask import Flask,redirect,render_template,url_for,session,request,flash

app = Flask(__name__)

app.secret_key = "my-secret-key"
@app.route("/",methods=["GET","POST"])
def form():
    if request.method == "POST":
        name = request.form.get("name")
        if not name:
            flash("Name cannot be empty")
            return redirect(url_for('form'))
        flash(f"Thank {name}, your feedback was saved")
        return redirect(url_for("thankyou"))
    return render_template("form.html")

#  good way redirect(url_for("thankyou"))  
#  works but not recommended redirect("/thankyou")
# url_for() is preferred because it generates URLs dynamically and avoids hardcoding paths.

@app.route("/thankyou")
def thankyou():
    return render_template("thankyou.html")