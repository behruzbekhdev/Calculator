from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/index")
def index():
    return "Hello World!"
   
@app.route("/just", methods=["GET", "POST"])
def just():
    result = ""
    if request.method == "POST":
        son1 = request.form["son1"]
        son2 = request.form["son2"]
        amal = request.form["amal"]

        if amal == "+":
            result = int(son1) + int(son2)
        elif amal == "-":
            result = int(son1) - int(son2)
        elif amal == "*":
            result = int(son1) * int(son2)
        elif amal == "/":
            result = int(son1) / int(son2)
        else:
            result = "ERROR"
    return render_template("just.html", result=result)
    
app.run(debug=True)