from flask import Flask, request, jsonify, render_template
from decorator import analyze_url

app = Flask(__name__, template_folder='../templates', static_folder='../static')

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check-url", methods=["POST"])
def check_url():
    data = request.get_json()
    url = data.get("url", "")

    if not url:
        return jsonify({"error": "No URL provided"}), 400

    result = analyze_url(url)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
