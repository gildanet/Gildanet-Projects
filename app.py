from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)

@app.route("/", methods=["GET", "POST"])
def index():
    contacts = load_contacts()
    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        if name and phone:
            contacts[name] = phone
            save_contacts(contacts)
    return render_template("index.html", contacts=contacts)

@app.route("/search", methods=["GET"])
def search_contact():
    query = request.args.get("query", "").lower()
    contacts = load_contacts()
    results = {name: phone for name, phone in contacts.items() if query in name.lower()}
    return render_template("index.html", contacts=results, search=query)

if __name__ == "__main__":
    app.run(debug=True)