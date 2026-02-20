from flask import Blueprint, render_template, request, jsonify
from .services import generate_response

main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("index.html")

@main.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")
    response = generate_response(message)
    return jsonify({"response": response})