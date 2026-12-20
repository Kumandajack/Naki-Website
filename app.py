from flask import Flask, render_template, request, redirect
app = Flask(__name__)
learners = []

@app.route("/")
def homepage():
	return render_template("Naki_homepage.html", learners = learners)
	
@app.route("/add", methods = ["POST"])
def add():
	name = request.form["learner"]
	learners.append(name)
	return redirect("/")


if __name__ == "__main__":
	app.run(host= "0.0.0.0", port = 5000, debug = True)
