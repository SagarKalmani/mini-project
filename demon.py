from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("form.html")

@app.route("/predict")
def predict():
    return render_template("predict.html")

@app.route("/ballers",methods=["GET","POST"])
def ballers():
    return render_template("ballers.html")

@app.route("/batters",methods=["GET","POST"])
def batters():
    return render_template("batters.html")

@app.route("/allrounder",methods=["GET","POST"])
def allrounder():
    return render_template("allrounder.html")

if __name__ == "__main__":
    app.run(debug=True)

