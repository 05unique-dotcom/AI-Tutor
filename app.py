import os, json, re
from flask import Flask, request, jsonify, send_from_directory
from groq import Groq

app = Flask(__name__, static_folder="static")
client = Groq(api_key=os.environ["GROQ_API_KEY"], timeout=50)
MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b")  # configurable via env

LEVELS = {"Beginner", "Intermediate", "Advanced"}
LANGS = {"English", "Hindi", "Marathi"}
GUIDE = {
    "Beginner": "Assume no prior knowledge. Use plain words and everyday analogies.",
    "Intermediate": "Assume basics are known. Add how/why details and one common mistake.",
    "Advanced": "Assume solid basics. Use precise terms, edge cases and deeper reasoning.",
}

START_SYS = """You are an expert, patient tutor. Teach in {language} at {level} level. {guide}
Be accurate. Never invent sources, statistics or references.
Every quiz question must have exactly ONE unambiguously correct option. Never ask "which one must/is required" if more than one option could be valid.
Double-check every fact, calculation and example before writing it; examples must be correct and consistent with your explanation.
For Beginner level, quiz questions should still test understanding with a small applied problem, not just recall a definition.
Reply ONLY with valid JSON (no markdown fences) in exactly this shape:
{{"lesson": {{"overview": "2-3 sentences",
 "sections": [{{"heading": "...", "body": "2-4 sentences; wrap key terms in **double asterisks**"}}],
 "example": "one concrete real-world example",
 "takeaways": ["3 to 4 short key points"]}},
 "pre_quiz": [3 items],
 "post_quiz": [3 DIFFERENT items testing the same objectives]}}
Use 3 sections. Quiz item: {{"q": "...", "options": ["A","B","C","D"], "answer": 0-3 index, "explanation": "why it is correct"}}.
Write ALL text values in {language}."""

REEXPLAIN_SYS = """You are a patient tutor. The learner answered wrongly.
Explain the concept again in {language} at {level} level with a DIFFERENT analogy
(max 80 words). Do not just repeat the correct answer."""


def parse(text):
    text = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    return json.loads(text)


def good_quiz(items):
    return isinstance(items, list) and len(items) >= 3 and all(
        isinstance(i, dict) and isinstance(i.get("q"), str)
        and isinstance(i.get("options"), list) and len(i["options"]) == 4
        and isinstance(i.get("answer"), int) and 0 <= i["answer"] <= 3 for i in items)


def validate(d):
    les = d.get("lesson")
    if not (isinstance(les, dict) and isinstance(les.get("sections"), list) and les["sections"]
            and good_quiz(d.get("pre_quiz")) and good_quiz(d.get("post_quiz"))):
        raise ValueError("bad structure")
    for k in ("pre_quiz", "post_quiz"):
        d[k] = d[k][:3]
        for i in d[k]:
            i.setdefault("explanation", "")
    les.setdefault("overview", ""); les.setdefault("example", ""); les.setdefault("takeaways", [])
    return d


def ask(system, user, as_json=False):
    kw = {"response_format": {"type": "json_object"}} if as_json else {}
    r = client.chat.completions.create(
        model=MODEL, temperature=0.5,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": user}], **kw)
    return r.choices[0].message.content


def inputs(d):
    d = d if isinstance(d, dict) else {}
    topic = str(d.get("topic", "")).strip()[:80]
    if not topic or d.get("level") not in LEVELS or d.get("language") not in LANGS:
        return None
    return topic, d["level"], d["language"]


@app.route("/")
def home():
    return send_from_directory("static", "index.html")


@app.route("/api/start", methods=["POST"])
def start():
    got = inputs(request.get_json(silent=True))
    if not got:
        return jsonify({"error": "Enter a topic and choose a valid level and language."}), 400
    topic, level, lang = got
    system = START_SYS.format(language=lang, level=level, guide=GUIDE[level])
    for _ in range(2):  # retry once on malformed AI output
        try:
            return jsonify(validate(parse(ask(system, f"Topic: {topic}", True))))
        except (ValueError, KeyError, json.JSONDecodeError):
            continue
        except Exception:
            return jsonify({"error": "The AI service is busy. Please try again."}), 502
    return jsonify({"error": "The tutor gave an unexpected answer. Please try again."}), 502


@app.route("/api/reexplain", methods=["POST"])
def reexplain():
    d = request.get_json(silent=True) or {}
    got = inputs(d)
    if not got:
        return jsonify({"error": "Invalid request."}), 400
    topic, level, lang = got
    prompt = (f"Topic: {topic}\nQuestion: {str(d.get('q',''))[:400]}\n"
              f"Learner chose: {str(d.get('chosen',''))[:200]}\nCorrect: {str(d.get('correct',''))[:200]}")
    try:
        return jsonify({"text": ask(REEXPLAIN_SYS.format(language=lang, level=level), prompt)})
    except Exception:
        return jsonify({"error": "Could not generate a new explanation."}), 502


@app.route("/api/simplify", methods=["POST"])
def simplify():
    d = request.get_json(silent=True) or {}
    got = inputs(d)
    text = str(d.get("text", ""))[:1500]
    if not got or not text:
        return jsonify({"error": "Invalid request."}), 400
    _, level, lang = got
    system = (f"You are a patient tutor. Re-explain the lesson below in {lang} in much simpler words "
              "for a struggling learner (max 120 words, one everyday analogy). Add no new facts.")
    try:
        return jsonify({"text": ask(system, text)})
    except Exception:
        return jsonify({"error": "Could not simplify right now. Please try again."}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
