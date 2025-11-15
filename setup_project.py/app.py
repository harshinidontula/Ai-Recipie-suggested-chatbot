from flask import Flask, render_template, request, redirect, jsonify
from flask_cors import CORS
import json, os, requests

app = Flask(__name__)
CORS(app)

# -----------------------
# SPOONACULAR API CONFIG
# -----------------------
SPOONACULAR_API_KEY = "9b9c6b832b514d8ab5165245b6cc19ab"  

# -----------------------
# USERS MANAGEMENT
# -----------------------
def load_users():
    if not os.path.exists("users.json"):
        with open("users.json", "w") as f:
            json.dump({}, f)
    with open("users.json", "r") as f:
        return json.load(f)

def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f, indent=4)

# -----------------------
# LOGIN, SIGNUP, HOME, CHATBOT
# -----------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")
    users = load_users()
    if email in users and users[email]["password"] == password:
        return redirect("/home")
    return "Invalid details! <a href='/'>Try again</a>"

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        fname = request.form["fname"]
        lname = request.form["lname"]
        email = request.form["email"]
        password = request.form["password"]
        users = load_users()
        if email in users:
            return "User already exists! <a href='/signup'>Try again</a>"
        users[email] = {"fname": fname, "lname": lname, "password": password}
        save_users(users)
        return redirect("/")
    return render_template("signup.html")

@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")

# -----------------------
# RECIPE CHATBOT (SPOONACULAR)
# -----------------------
@app.route("/get_recipe", methods=["POST"])
def get_recipe():
    data = request.json
    ingredients = data.get("ingredients", "").strip()
    if not ingredients:
        return jsonify({"error": "Ingredients required"}), 400

    try:
        # Search recipes by ingredients
        search_url = "https://api.spoonacular.com/recipes/findByIngredients"
        params = {
            "ingredients": ingredients,
            "number": 1,
            "apiKey": "9b9c6b832b514d8ab5165245b6cc19ab"

        }
        search_resp = requests.get(search_url, params=params).json()
        if not search_resp:
            return jsonify({"recipe": "No recipe found for these ingredients."})

        # Get recipe details
        recipe_id = search_resp[0]["id"]
        info_url = f"https://api.spoonacular.com/recipes/{recipe_id}/information"
        info_resp = requests.get(info_url, params={"apiKey": SPOONACULAR_API_KEY}).json()

        title = info_resp["title"]
        instructions = info_resp.get("instructions") or "No instructions available."
        recipe_text = f"Recipe: {title}\n\nInstructions:\n{instructions}"


        return jsonify({"recipe": recipe_text})

    except Exception as e:       
        return jsonify({"recipe": f"Error: {str(e)}"})

# -----------------------
# RUN APP
# -----------------------
if __name__ == "__main__":
    app.run(debug=True)