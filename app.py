from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    complexity = ""
    reason = ""

    if request.method == "POST":
        code = request.form.get("code", "")
        n = request.form.get("n", "0")

        if n.isdigit():
            n = int(n)
        else:
            n = 0

        loops = code.count("for") + code.count("while")
        recursion = "solve(" in code

        if recursion and loops > 0:
            complexity = "O(n log n)"
        elif recursion:
            complexity = "O(2^n)"
        elif loops == 1:
            complexity = "O(n)"
        elif loops == 2:
            complexity = "O(n^2)"
        elif loops >= 3:
            complexity = "O(n^3)"
        else:
            complexity = "O(1)"

        if complexity == "O(n^2)" and n >= 100000:
            reason = "Nested loops cause TLE"
        elif complexity == "O(2^n)" and n > 30:
            reason = "Exponential recursion causes TLE"
        else:
            reason = "Likely to pass"

    return render_template("index.html", complexity=complexity, reason=reason)

if __name__ == "__main__":
    app.run(debug=True)
