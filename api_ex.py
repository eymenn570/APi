
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__. template_folder="pages")

GITHUB = "https://api.github.com"
KICK = "https://api.kick.com"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/github", methods=["POST"])
def github_api():
    data = request.json or {}
    action = data.get("action")
    query = data.get("query", "").strip()

    if not query:
        return jsonify({"error": "Arama bilgisi gerekli."}), 400

    endpoints = {
        "user": f"{GITHUB}/users/{query}",
        "repo": f"{GITHUB}/repos/{query}",
        "search": f"{GITHUB}/search/repositories"
    }

    if action not in endpoints:
        return jsonify({"error": "Geçersiz işlem."}), 400

    params = {"q": query} if action == "search" else None

    try:
        response = requests.get(
            endpoints[action],
            params=params,
            headers={"Accept": "application/vnd.github+json"},
            timeout=15
        )
        return jsonify({
            "status": response.status_code,
            "data": response.json()
        })
    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 500


@app.route("/api/kick", methods=["POST"])
def kick_api():
    data = request.json or {}

    action = data.get("action")
    query = data.get("query", "").strip()
    token = data.get("token", "").strip()

    endpoints = {
        "user": "/public/v1/users",
        "channel": "/public/v1/channels",
        "livestreams": "/public/v1/users/livestreams"
    }

    if action not in endpoints:
        return jsonify({"error": "Geçersiz Kick işlemi."}), 400

    if not token or not query:
        return jsonify({"error": "Token ve ID gerekli."}), 400

    params = {
        "id" if action == "user" else "broadcaster_user_id": query
    }

    try:
        response = requests.get(
            KICK + endpoints[action],
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/json"
            },
            params=params,
            timeout=15
        )

        try:
            result = response.json()
        except ValueError:
            result = {"message": response.text}

        return jsonify({
            "status": response.status_code,
            "data": result
        })

    except requests.RequestException as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
    
