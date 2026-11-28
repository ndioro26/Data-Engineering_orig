from flask import Flask, jsonify, render_template, request

from database import get_recent_searches, init_db, save_search
from search import run_search

app = Flask(__name__)

VALID_MODES = {"internet", "ai"}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search():
    data = request.get_json(silent=True) or {}
    term = (data.get("term") or "").strip()
    mode = data.get("mode", "internet")

    if not term:
        return jsonify({"error": "Search term is required"}), 400
    if mode not in VALID_MODES:
        return jsonify({"error": "Invalid search mode"}), 400

    # 1. Save the search term to PostgreSQL
    try:
        search_id = save_search(term, mode)
    except Exception as e:
        app.logger.exception("Database error")
        return jsonify({"error": f"Could not save search: {e}"}), 500

    # 2. Use the same term in your Python search script
    try:
        results = run_search(term, mode)
    except Exception as e:
        app.logger.exception("Search error")
        return jsonify({"error": f"Search failed: {e}", "id": search_id}), 502

    return jsonify({"id": search_id, "term": term, "mode": mode, "results": results})


@app.route("/history")
def history():
    """View recently saved searches as JSON."""
    return jsonify(get_recent_searches())


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
