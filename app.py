from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# Candidate info
candidates = {
    "1": {"name": "Yacin", "image": "Yacine.png"},
    "2": {"name": "Korka", "image": "korka.png"},
}

DATA_FILE = "votes.json"

# Load data from JSON file
def load_data():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w") as f:
            json.dump({"votes": {}, "results": {key: 0 for key in candidates}}, f)

    with open(DATA_FILE, "r") as f:
        data = json.load(f)
    return data["votes"], data["results"]

# Save data to JSON file
def save_data(votes, results):
    with open(DATA_FILE, "w") as f:
        json.dump({"votes": votes, "results": results}, f, indent=4)

# Load at startup
votes, results = load_data()

@app.route("/", methods=["GET", "POST"])
def index():
    global votes, results

    if request.method == "POST":
        phone = request.form.get("phone").strip()
        choice = request.form.get("candidate")

        if not phone or choice not in candidates:
            return render_template("index.html", candidates=candidates, error="Invalid input.")

        if phone in votes:
            return render_template("index.html", candidates=candidates, error="You have already voted.")

        # Save vote
        votes[phone] = choice
        results[choice] += 1
        save_data(votes, results)

        return redirect(url_for("thank_you"))

    return render_template("index.html", candidates=candidates)

@app.route("/thank-you")
def thank_you():
    return "<h2> Thank you for voting!</h2><a href='/'>Back</a>"

@app.route("/results")
def show_results():
    return render_template("results.html", candidates=candidates, results=results)

if __name__ == "__main__":
    app.run(debug=True)
