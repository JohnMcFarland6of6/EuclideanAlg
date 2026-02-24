from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    answer = ""
    if(request.method == "POST"):
        a = int(request.form["a"])
        b = int(request.form["b"])
        s, t = gcd(a,b)
        if(a > b):
            temp = a
            a = b
            b = temp
        answer = a*s.pop() + b*t.pop()
        return render_template("index.html", answer = f"The greatest common denominator is {answer}")
    else:
        return render_template("index.html", answer = answer)

def gcd(a,b):
    q = []
    s = [1, 0]
    t = [0, 1]
    if(a > b):
        temp = a
        a = b
        b = temp
    i = 2
    while(a%b != 0):
        q.append(a//b)
        temp = a
        a = b
        b = temp % b
    q.append((a//b))
    for i in range(2,len(q)+1):
        s.append(s[i-2] - q[i-2]*s[i-1])
        t.append(t[i-2] - q[i-2]*t[i-1])
    return s, t

if __name__ == "__main__":
    app.run(debug=True)