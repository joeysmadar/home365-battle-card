# Home365 Reputation Battle Card

Interactive objection-handling reference for the sales team: 7 complaint
categories, 21 ready responses with copy buttons, proactive openers, and a
review-progress tracker.

## Run locally
    pip install -r requirements.txt
    python app.py
Open http://localhost:5002

## Deploy (Render)
Upload this folder to its own GitHub repo (files at top level), then on Render:
New + -> Web Service -> pick the repo -> Create. render.yaml is auto-detected.
No API keys needed.

## Updating content
All scripts/responses live in index.html. Edit it directly on GitHub
(pencil icon -> commit) and Render redeploys automatically.
