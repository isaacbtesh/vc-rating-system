"""
VC Rating System
A Flask app that takes a startup's team, idea, and investor info and asks GPT
for a 1-10 rating, a success-chance percentage, and a brief explanation.

Originally built September 2024 as a side project. Updated for public release
to use the modern OpenAI SDK (>= 1.0) and a current model.
"""
import os
from flask import Flask, render_template, request
from openai import OpenAI

# Read OpenAI key from environment (set OPENAI_API_KEY in your environment or .env)
api_gpt_key = os.environ.get("OPENAI_API_KEY")
if not api_gpt_key:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Copy .env.example to .env and add your key, "
        "or export OPENAI_API_KEY in your shell before running the app."
    )

client = OpenAI(api_key=api_gpt_key)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        team_info = request.form.get("team_info", "").strip()
        idea_info = request.form.get("idea_info", "").strip()
        investors_info = request.form.get("investors_info", "").strip()

        if not (team_info and idea_info):
            return render_template(
                "index.html",
                analysis="Please fill in at least the team and idea sections.",
            )

        analysis = analyze_startup(team_info, idea_info, investors_info)
        return render_template("index.html", analysis=analysis)
    return render_template("index.html")


def analyze_startup(team: str, idea: str, investors: str) -> str:
    """Ask GPT to rate a startup based on team, idea, and investor info."""
    prompt = f"""Analyze this startup as a venture capitalist would.

Team: {team}
Idea: {idea}
Investors: {investors or "(none specified)"}

Respond in this exact format:

Rating: <1-10>
Success chance: <0-100>%
Explanation:
- <strength 1>
- <strength 2>
- <weakness 1>
- <weakness 2>
- <single biggest risk>

Be honest and specific. Reference details from the inputs."""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.4,
            max_tokens=400,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"An error occurred while contacting OpenAI: {e}"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5051)
