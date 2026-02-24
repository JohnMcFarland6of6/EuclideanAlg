from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    if(request.method == "POST"):
        a = int(request.form["a"])
        b = int(request.form["b"])
        answer = gcd(a,b)
        return render_template("index.html", answer = answer)
    else:
        return render_template("index.html", answer = answer)

def extended_gcd(a,b):
    if(a < b):
        temp = a
        a = b
        b = temp
    while(a%b != 0):
        pass




if __name__ == "__main__":
    app.run(debug=True)