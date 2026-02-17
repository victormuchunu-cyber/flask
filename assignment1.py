from flask import *

app = Flask(__name__)

@app.route("/simple-interest", methods=["GET"])
def simple_interest():

    principal = 20000
    rate = 7
    time = 8

    si = (principal * rate * time) / 100

    return jsonify({
        "principal": principal,
        "rate": f"{rate}%",
        "time_years": time,
        "simple_interest": si
    })

if __name__ == "__main__":
    app.run(debug=True)
