"""Home365 Reputation Battle Card — sales team objection-handling app.

Run:  pip install -r requirements.txt && python app.py  ->  http://localhost:5002
The content lives in index.html — edit it there and redeploy to update.
"""
import os
from flask import Flask, send_file

HERE = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__)


@app.route("/")
def index():
    return send_file(os.path.join(HERE, "index.html"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5002))
    print(f"Home365 Battle Card → http://localhost:{port}")
    app.run(host="0.0.0.0", port=port, debug=False)
