import os, json
from flask import Flask, request, jsonify, send_from_directory
from groq import Groq

app = Flask(__name__, static_folder="static")
client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODEL = "llama-3.3-70b-versatile"


def ask(system, user, as_json=False):
    kw = {"response_format": {"type": "json_object"}} if as_json else {}
    r = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": user}],
        temperature=0.5,
        **kw,
    )
    return r.choices[0].message.content


START_SYS = """You are a patient personal tutor. Reply ONLY with JSON:
{
 "lesson": "short, simple explanation (max 150 words) with one everyday example",
 "pre_quiz": [3 items],
 "post_quiz": [3 DIFFERENT items covering the same lesson]
}
Each quiz item: {"q": "...", "options": ["A","B","C","D"], "answer": 0-3 index}.
Write everything in the learner's language and level."""

REEXPLAIN_SYS = """You are a patient tutor. The learner got a question wrong.
Explain the concept again in a DIFFERENT way (new analogy, max 80 words),
in the learner's language. Do not just repeat the answer."""


@app.route("/")
def home():
    return send_from_directory("static", "index.html")


@app.route("/api/start", methods=["POST"])
def start():
    d = request.json
    prompt = f"Topic: {d['topic']}\nLevel: {d['level']}\nLanguage: {d['language']}"
    try:
        return jsonify(json.loads(ask(START_SYS, prompt, True)))
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/reexplain", methods=["POST"])
def reexplain():
    d = request.json
    prompt = (f"Topic: {d['topic']}\nLanguage: {d['language']}\nLevel: {d['level']}\n"
              f"Question: {d['q']}\nLearner chose: {d['chosen']}\nCorrect: {d['correct']}")
    try:
        return jsonify({"text": ask(REEXPLAIN_SYS, prompt)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))