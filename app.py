<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="AI Tutor: your personal AI learning companion.">
<title>AI Tutor – Understand Anything. Learn Everything. Your Way.</title>
<style>
:root{--navy:#10172a;--indigo:#625bff;--violet:#8b5cf6;--cyan:#38bdf8;--bg:#f5f7fc;--card:#fff;--line:#e3e8f4;--muted:#5b6479;--ok:#15803d;--bad:#b91c1c}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Inter,Manrope,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--navy);line-height:1.6;font-size:16px}
button,input,select{font:inherit}
:focus-visible{outline:3px solid var(--cyan);outline-offset:2px}
.wrap{max-width:720px;margin:0 auto;padding:0 16px}
nav{position:sticky;top:0;z-index:5;background:#fffffff0;backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;align-items:center;justify-content:space-between;height:56px;gap:8px}
.logo{display:flex;align-items:center;gap:8px;font-weight:800;color:var(--navy);text-decoration:none}
.logo svg{width:28px;height:28px}
.links{display:flex;gap:4px;align-items:center}
.links a{color:var(--muted);text-decoration:none;font-size:14px;padding:8px 10px;border-radius:8px}
.links a:hover{color:var(--indigo)}
.cta{background:var(--indigo);color:#fff!important;font-weight:700}
@media(max-width:520px){.links .opt-link{display:none}}
.btn{display:block;width:100%;border:0;border-radius:12px;padding:14px 18px;font-weight:700;font-size:16px;color:#fff;background:linear-gradient(135deg,var(--indigo),var(--violet));cursor:pointer;box-shadow:0 8px 20px #625bff33;min-height:48px}
.btn:disabled{opacity:.6;cursor:not-allowed}
.btn.alt{background:#fff;color:var(--indigo);border:1.5px solid var(--indigo);box-shadow:none}
.hero{background:var(--navy);color:#fff;padding:40px 0 56px;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;right:-90px;top:-90px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle,#625bff80,transparent 70%)}
.hero h1{font-size:clamp(28px,7vw,44px);line-height:1.15;margin:0 0 12px;letter-spacing:-.5px}
.hero h1 span{background:linear-gradient(90deg,var(--cyan),var(--violet));-webkit-background-clip:text;background-clip:text;color:transparent}
.tag{color:var(--cyan);font-weight:700;font-size:13px;letter-spacing:.6px;text-transform:uppercase;margin-bottom:10px}
.hero p{color:#c9d2ea;margin:0 0 20px;max-width:560px}
.hero .row{display:flex;gap:10px;flex-wrap:wrap}.hero .row .btn{width:auto;flex:1 1 180px}
.hero .btn.alt{background:transparent;color:#fff;border-color:#ffffff66}
.pills{display:flex;gap:8px;flex-wrap:wrap;margin-top:20px}
.pills li{list-style:none;font-size:13px;background:#ffffff14;border:1px solid #ffffff22;padding:6px 12px;border-radius:99px}
.pills{padding:0}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px;box-shadow:0 6px 24px #10172a0d;margin:16px 0;animation:in .25s ease}
@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
h2{font-size:22px;margin:0 0 6px;letter-spacing:-.2px}h3{margin:18px 0 6px;font-size:17px;color:var(--indigo)}
.sub{color:var(--muted);margin:0 0 14px;font-size:15px}
label,.lbl{display:block;font-size:13px;font-weight:700;color:var(--muted);margin:14px 0 6px;text-transform:uppercase;letter-spacing:.5px}
input,select{width:100%;padding:13px;border:1.5px solid var(--line);border-radius:12px;background:#fff;color:var(--navy);min-height:48px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.chip{background:#eef0ff;color:#3f3ac7;border:0;border-radius:99px;padding:8px 13px;font-size:14px;cursor:pointer;min-height:40px}
.chip[aria-pressed=true]{background:var(--indigo);color:#fff}
.seg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.seg button{padding:12px 4px;border:1.5px solid var(--line);background:#fff;border-radius:12px;cursor:pointer;font-weight:600;min-height:48px;color:var(--navy)}
.seg button[aria-pressed=true]{border-color:var(--indigo);background:#eef0ff;color:#3f3ac7}
.steps{display:flex;gap:4px;margin:16px 0 0}.steps i{flex:1;height:5px;border-radius:9px;background:var(--line)}
.steps i.on{background:var(--indigo)}.steps i.done{background:var(--cyan)}
.steplbl{font-size:13px;color:var(--muted);margin:6px 0 0}
.center{text-align:center}
.spin{width:44px;height:44px;border:4px solid var(--line);border-top-color:var(--indigo);border-radius:50%;margin:8px auto 14px;animation:r .9s linear infinite}
@keyframes r{to{transform:rotate(360deg)}}
.bar{height:8px;background:var(--line);border-radius:9px;overflow:hidden}.bar b{display:block;height:100%;background:linear-gradient(90deg,var(--indigo),var(--cyan));transition:width .3s}
.qn{font-size:13px;font-weight:700;color:var(--indigo);margin:12px 0 4px}
.q{font-size:19px;font-weight:700;margin:0 0 12px}
.opt{display:flex;gap:12px;align-items:flex-start;width:100%;text-align:left;margin:8px 0;padding:13px;border:1.5px solid var(--line);border-radius:12px;background:#fff;cursor:pointer;color:var(--navy);min-height:52px}
.opt span{flex:none;width:28px;height:28px;border-radius:8px;background:#eef0ff;color:#3f3ac7;text-align:center;line-height:28px;font-weight:700;font-size:14px}
.opt.ok{border-color:var(--ok);background:#f0fdf4}.opt.ok span{background:var(--ok);color:#fff}
.opt.bad{border-color:var(--bad);background:#fef2f2}.opt.bad span{background:var(--bad);color:#fff}
.note{margin-top:12px;padding:12px 14px;border-radius:12px;background:#eef9ff;border-left:4px solid var(--cyan);font-size:15px}
.note.ex{background:#f5f0ff;border-color:var(--violet)}
.lesson p{margin:6px 0}.lesson b{color:#3f3ac7}
.take{padding-left:20px}.take li{margin:4px 0}
.meta{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.meta span{font-size:13px;background:#eef0ff;color:#3f3ac7;padding:4px 10px;border-radius:99px;font-weight:600}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:14px 0}
.stat{background:var(--bg);border-radius:12px;padding:12px 6px;text-align:center}
.stat b{display:block;font-size:24px}.stat small{color:var(--muted);font-size:12px}
.row2{margin:12px 0}.row2 div.h{display:flex;justify-content:space-between;font-weight:600;font-size:14px;margin-bottom:5px}
.stack{display:grid;gap:10px;margin-top:14px}
.hist li{display:flex;justify-content:space-between;gap:8px;padding:10px 0;border-bottom:1px solid var(--line);font-size:15px;list-style:none}
.hist{padding:0;margin:0}.badges{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.bd{font-size:13px;padding:6px 12px;border-radius:99px;background:#f1f3f9;color:#8590a8}.bd.on{background:#eefbf3;color:var(--ok);font-weight:700}
.err{background:#fef2f2;border:1px solid #fecaca;color:var(--bad);padding:12px;border-radius:12px;margin-top:12px;font-size:15px}
.feat{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.feat div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}
.feat b{display:block;margin-bottom:4px}.feat p{margin:0;color:var(--muted);font-size:15px}
footer{text-align:center;color:var(--muted);font-size:13px;padding:24px 16px}
.hide{display:none!important}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
@media(min-width:700px){.card{padding:28px}.hero{padding:64px 0 80px}}
#flow{scroll-margin-top:70px}
code{background:#eef0ff;color:#3f3ac7;padding:1px 6px;border-radius:6px;font-size:.92em}
.hero h1{text-wrap:balance}.hero{padding-bottom:40px}
.art{display:block;margin:24px 0 0;max-width:340px;width:100%}
.btn.alt.dark{margin-top:14px}
</style>
</head>
<body>
<nav aria-label="Main"><div class="wrap">
  <a class="logo" href="#home" aria-label="AI Tutor home"><svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#625bff"/><path d="M16 7l9 4.5-9 4.5-9-4.5L16 7zm-5 8.5v4c0 1.4 2.2 3 5 3s5-1.6 5-3v-4l-5 2.5-5-2.5z" fill="#fff"/></svg>AI Tutor</a>
  <div class="links"><a class="opt-link" href="#how">How it works</a><a class="opt-link" href="#features">Features</a><a class="cta" href="#setup" id="navStart">Start Learning</a></div>
</div></nav>

<header class="hero" id="home"><div class="wrap">
  <div class="tag">Your Personal AI Learning Companion</div>
  <h1>Learning, <span>Reimagined</span> with AI.</h1>
  <p>Your personal AI tutor explains complex topics in simple language, adapts to your level and helps you understand concepts through interactive learning.</p>
  <div class="row"><a class="btn" href="#setup" style="text-decoration:none;text-align:center">Start Learning</a><a class="btn alt" href="#features" style="text-decoration:none;text-align:center">Explore Features</a></div>
  <ul class="pills"><li>Your language</li><li>Your level</li><li>Measured improvement</li></ul>
  <svg class="art" viewBox="0 0 340 120" role="img" aria-label="Illustration: scores rising from before to after the lesson"><rect x="1" y="1" width="338" height="118" rx="16" fill="#ffffff0d" stroke="#ffffff30"/><text x="18" y="30" fill="#c9d2ea" font-size="13" font-family="sans-serif">Before</text><rect x="18" y="38" width="150" height="10" rx="5" fill="#ffffff26"/><rect x="18" y="38" width="50" height="10" rx="5" fill="#8590a8"/><text x="18" y="76" fill="#fff" font-size="13" font-family="sans-serif">After</text><rect x="18" y="84" width="150" height="10" rx="5" fill="#ffffff26"/><rect x="18" y="84" width="140" height="10" rx="5" fill="#38bdf8"/><circle cx="270" cy="60" r="34" fill="#625bff"/><path d="M254 60l11 11 21-23" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>
</div></header>

<main class="wrap">
  <section id="setup" class="card" aria-labelledby="setupH">
    <h2 id="setupH">What do you want to learn?</h2>
    <p class="sub">Understand Anything. Learn Everything. Your Way.</p>
    <label for="topic">Topic</label>
    <input id="topic" maxlength="80" placeholder="Type any topic, or pick one below" autocomplete="off">
    <div class="chips" id="chips" role="group" aria-label="Suggested topics"></div>
    <div class="lbl">Learning level</div>
    <div class="seg" id="levels" role="group" aria-label="Learning level"></div>
    <div class="lbl">Preferred language</div>
    <div class="seg" id="langs" role="group" aria-label="Language"></div>
    <div id="setupErr" class="err hide" role="alert"></div>
    <button class="btn" id="go" style="margin-top:18px">Create My Personalized Lesson →</button>
  </section>

  <section id="progress" class="card hide" aria-labelledby="progH"><h2 id="progH">Your progress</h2>
    <p class="sub" id="progSub"></p><ul class="hist" id="hist"></ul>
    <div class="lbl">Achievements</div><div class="badges" id="badges"></div></section>

  <section id="flow" class="hide" aria-live="polite">
    <div class="steps" id="steps" aria-hidden="true"></div><div class="steplbl" id="steplbl"></div>
    <div id="stage"></div>
  </section>

  <section id="how" style="margin-top:28px"><h2>How it works</h2>
    <div class="feat"><div><b>1. Pre-quiz</b><p>See what you already know.</p></div><div><b>2. Personal lesson</b><p>Written for your level and language.</p></div><div><b>3. Post-quiz</b><p>Wrong answer? The tutor re-explains differently.</p></div></div></section>
  <section id="features" style="margin-top:28px"><h2>Features</h2>
    <div class="feat"><div><b>Adaptive re-explanation</b><p>New analogy whenever you get stuck.</p></div><div><b>English, Hindi, Marathi</b><p>Lessons, quizzes and feedback in your language.</p></div><div><b>Real results</b><p>Scores calculated from your actual answers.</p></div><div><b>Saved on this device</b><p>History and achievements stay in your browser.</p></div></div></section>
</main>
<footer>AI Tutor · Homingo Hackathon · LLM apps · C3 · AI can make mistakes, verify important facts.</footer>

<script>
const $ = id => document.getElementById(id);
const TOPICS = ["Python Programming","Artificial Intelligence","Machine Learning","Data Structures","Mathematics","Physics","Biology","GST Basics","Internet and Technology"];
const LEVELS = ["Beginner","Intermediate","Advanced"], LANGS = ["English","Hindi","Marathi"];
const MSGS = ["Understanding your topic…","Writing a lesson for your level…","Preparing quiz questions…","Almost ready…"];
const STEPS = ["Pre-quiz","Lesson","Post-quiz","Results"];
let S = { level: "Beginner", language: "English" }, busy = false, timer;

const esc = t => String(t ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const rich = t => esc(t).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/`([^`]+)`/g, "<code>$1</code>").replace(/\n/g, "<br>");

/* ---------- setup controls ---------- */
function seg(id, list, key) {
  const box = $(id);
  box.innerHTML = list.map(v => `<button type="button" aria-pressed="${S[key]===v}">${v}</button>`).join("");
  box.onclick = e => { const b = e.target.closest("button"); if (!b) return; S[key] = b.textContent;
    box.querySelectorAll("button").forEach(x => x.setAttribute("aria-pressed", x === b)); };
}
seg("levels", LEVELS, "level"); seg("langs", LANGS, "language");
$("chips").innerHTML = TOPICS.map(t => `<button type="button" class="chip" aria-pressed="false">${t}</button>`).join("");
$("chips").onclick = e => { const b = e.target.closest(".chip"); if (!b) return; $("topic").value = b.textContent;
  $("chips").querySelectorAll(".chip").forEach(x => x.setAttribute("aria-pressed", x === b)); };
$("topic").addEventListener("keydown", e => { if (e.key === "Enter") start(); });
$("go").onclick = start;

/* ---------- history & achievements (real data only, localStorage) ---------- */
const load = () => { try { return JSON.parse(localStorage.getItem("aitutor.history") || "[]"); } catch { return []; } };
function save(rec) { try { localStorage.setItem("aitutor.history", JSON.stringify([rec, ...load()].slice(0, 20))); } catch {} }
function renderProgress() {
  const h = load(); $("progress").classList.toggle("hide", !h.length); if (!h.length) return;
  $("progSub").textContent = `${h.length} session${h.length > 1 ? "s" : ""} completed on this device.`;
  $("hist").innerHTML = h.slice(0, 5).map(r => `<li><span><b>${esc(r.topic)}</b><br><small>${esc(r.level)} · ${esc(r.language)} · ${new Date(r.date).toLocaleDateString()}</small></span><span>${r.pre}/${r.n} → <b>${r.post}/${r.n}</b></span></li>`).join("");
  const topics = new Set(h.map(r => r.topic.toLowerCase())), days = new Set(h.map(r => r.date.slice(0, 10)));
  const A = [["First Lesson Completed", h.length >= 1], ["Quiz Champion (perfect post-quiz)", h.some(r => r.post === r.n)],
    ["Five Topics Explored", topics.size >= 5], ["Consistent Learner (3 days)", days.size >= 3]];
  $("badges").innerHTML = A.map(([n, on]) => `<span class="bd ${on ? "on" : ""}">${on ? "✓ " : ""}${n}</span>`).join("");
}
renderProgress();

/* ---------- flow helpers ---------- */
function stage(html, step) {
  $("flow").classList.remove("hide"); $("stage").innerHTML = html;
  $("steps").innerHTML = STEPS.map((_, i) => `<i class="${i < step ? "done" : i === step ? "on" : ""}"></i>`).join("");
  $("steplbl").textContent = step == null ? "" : `Step ${step + 1} of ${STEPS.length}: ${STEPS[step]}`;
  $("flow").scrollIntoView({ behavior: "smooth", block: "start" });
}
async function api(path, body) {
  const ctl = new AbortController(), t = setTimeout(() => ctl.abort(), 90000);
  try {
    const r = await fetch(path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body), signal: ctl.signal });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(d.error || "Something went wrong.");
    return d;
  } catch (e) { throw new Error(e.name === "AbortError" ? "This is taking too long. The server may be waking up, please try again." : e.message === "Failed to fetch" ? "Network problem. Check your connection and try again." : e.message); }
  finally { clearTimeout(t); }
}

/* ---------- start ---------- */
async function start() {
  if (busy) return;
  S.topic = $("topic").value.trim();
  if (!S.topic) { $("setupErr").textContent = "Please enter or choose a topic."; $("setupErr").classList.remove("hide"); $("topic").focus(); return; }
  $("setupErr").classList.add("hide"); busy = true; $("go").disabled = true;
  let i = 0;
  stage(`<div class="card center"><div class="spin"></div><b>Preparing your personalized session</b><p class="sub">${esc(S.topic)} · ${esc(S.level)} · ${esc(S.language)}</p><p id="lm" class="sub">${MSGS[0]}</p><p class="sub"><small>The first request can take up to a minute while the server wakes up.</small></p></div>`, null);
  timer = setInterval(() => { const e = $("lm"); if (e) e.textContent = MSGS[Math.min(++i, MSGS.length - 1)]; }, 3500);
  try {
    S.data = await api("/api/start", { topic: S.topic, level: S.level, language: S.language });
    S.pre = 0; S.post = 0; S.wrong = [];
    runQuiz(S.data.pre_quiz, "pre", showLesson);
  } catch (e) {
    stage(`<div class="card"><h2>Couldn't create your lesson</h2><div class="err" role="alert">${esc(e.message)}</div><button class="btn" style="margin-top:14px" onclick="location.hash='#setup';$('flow').classList.add('hide')">Try again</button></div>`, null);
  } finally { clearInterval(timer); busy = false; $("go").disabled = false; }
}

/* ---------- quiz (with Previous navigation) ---------- */
function runQuiz(items, kind, done) {
  let i = 0; const A = [], R = []; const step = kind === "pre" ? 0 : 2;
  function fb(idx) {
    const it = items[idx], a = A[idx], answered = a !== undefined, right = a === it.answer;
    let html = "";
    if (answered) {
      html += `<div class="note"><b>${right ? "Correct." : "Not quite."}</b> ${esc(it.explanation)}</div>`;
      if (!right && kind === "post") html += `<div class="note ex" id="re">${R[idx] ? "<b>Explained differently:</b><br>" + rich(R[idx]) : R[idx] === "" ? "A new explanation isn't available right now. Review the explanation above." : "Your tutor is finding a new way to explain this…"}</div>`;
    }
    html += `<div class="stack">${answered ? `<button class="btn" id="nx">${idx === items.length - 1 ? "Continue →" : "Next question →"}</button>` : ""}${idx > 0 ? `<button class="btn alt" id="pv">← Previous question</button>` : ""}</div>`;
    $("fb").innerHTML = html;
    if ($("nx")) $("nx").onclick = () => { i++; render(); };
    if ($("pv")) $("pv").onclick = () => { i--; render(); };
  }
  function render() {
    if (i >= items.length) {
      S[kind] = A.filter((k, x) => k === items[x].answer).length;
      S[kind + "A"] = A; S.re = R; return done();
    }
    const it = items[i], a = A[i];
    stage(`<div class="card"><div class="bar" role="progressbar" aria-valuemin="0" aria-valuemax="${items.length}" aria-valuenow="${i}"><b style="width:${i / items.length * 100}%"></b></div>
      <div class="qn">${kind === "pre" ? "Pre-quiz: check what you know" : "Post-quiz: what did you learn?"} · Question ${i + 1} of ${items.length}</div>
      <p class="q">${esc(it.q)}</p>
      ${it.options.map((o, k) => `<button class="opt ${a === undefined ? "" : k === it.answer ? "ok" : k === a ? "bad" : ""}" data-k="${k}" ${a === undefined ? "" : "disabled"} aria-label="Option ${"ABCD"[k]}: ${esc(o)}"><span>${"ABCD"[k]}</span>${esc(o)}</button>`).join("")}
      <div id="fb"></div></div>`, step);
    
document.querySelectorAll(".opt").forEach(b => b.onclick = () => pick(+b.dataset.k));
    fb(i);
  }
  async function pick(k) {
    const idx = i, it = items[idx];
    if (A[idx] !== undefined) return;
    A[idx] = k;
    document.querySelectorAll(".opt").forEach(b => b.disabled = true);
    if (k !== it.answer && kind === "post") R[idx] = null;
    render(); $("nx") && $("nx").focus();
    if (k !== it.answer && kind === "post") {
      let text = "";
      try { text = (await api("/api/reexplain", { topic: S.topic, level: S.level, language: S.language, q: it.q, chosen: it.options[k], correct: it.options[it.answer] })).text; } catch {}
      R[idx] = text || "";
      if (i === idx && $("fb")) fb(idx);
    }
  }
  render();
}

/* ---------- lesson ---------- */
function showLesson() {
  const L = S.data.lesson;
  stage(`<article class="card lesson"><div class="meta"><span>${esc(S.level)}</span><span>${esc(S.language)}</span></div>
    <h2>${esc(S.topic)}</h2><p>${rich(L.overview)}</p>
    ${L.sections.map(s => `<h3>${esc(s.heading)}</h3><p>${rich(s.body)}</p>`).join("")}
    ${L.example ? `<div class="note ex"><b>Real-world example</b><br>${rich(L.example)}</div>` : ""}
    ${L.takeaways.length ? `<h3>Key takeaways</h3><ul class="take">${L.takeaways.map(t => `<li>${rich(t)}</li>`).join("")}</ul>` : ""}
    <button class="btn alt" id="sm" style="margin-top:18px">Explain this more simply</button><div id="smOut"></div>
    <button class="btn" id="pq" style="margin-top:14px">I'm ready, take the post-quiz →</button></article>`, 1);
  $("pq").onclick = () => runQuiz(S.data.post_quiz, "post", finish);
  $("sm").onclick = async () => {
    const b = $("sm"); b.disabled = true; b.textContent = "Simplifying…";
    const text = [L.overview, ...L.sections.map(s => s.heading + ". " + s.body)].join("\n");
    try { $("smOut").innerHTML = `<div class="note ex"><b>In simpler words</b><br>${rich((await api("/api/simplify", { topic: S.topic, level: S.level, language: S.language, text })).text)}</div>`; b.textContent = "Explain this more simply"; }
    catch (e) { $("smOut").innerHTML = `<div class="err" role="alert">${esc(e.message)}</div>`; b.textContent = "Try again: explain more simply"; }
    b.disabled = false;
  };
}

/* ---------- results ---------- */
function finish() {
  S.wrong = S.data.post_quiz.map((it, x) => ({ it, x })).filter(o => S.postA[o.x] !== o.it.answer)
    .map(o => ({ q: o.it.q, chosen: o.it.options[S.postA[o.x]], correct: o.it.options[o.it.answer], why: o.it.explanation, again: S.re[o.x] || "" }));
  const n = S.data.post_quiz.length, gain = S.post - S.pre, pct = x => Math.round(x / n * 100);
  save({ topic: S.topic, level: S.level, language: S.language, pre: S.pre, post: S.post, n, date: new Date().toISOString() });
  const msg = S.post === n ? "Excellent, you've mastered this topic." : gain > 0 ? "Good progress. Review the questions below to close the gaps." : "Keep going. Re-read the lesson and retry.";
  stage(`<div class="card"><h2>Your results</h2><p class="sub">${esc(S.topic)} · ${esc(S.level)} · ${esc(S.language)}</p>
    <div class="stats"><div class="stat"><b>${S.pre}/${n}</b><small>Before learning</small></div><div class="stat"><b>${S.post}/${n}</b><small>After learning</small></div><div class="stat"><b>${gain > 0 ? "+" : ""}${gain}</b><small>Improvement</small></div></div>
    <div class="row2"><div class="h"><span>Before</span><span>${pct(S.pre)}%</span></div><div class="bar"><b style="width:${pct(S.pre)}%;background:#9aa3b8"></b></div></div>
    <div class="row2"><div class="h"><span>After</span><span>${pct(S.post)}%</span></div><div class="bar"><b style="width:${pct(S.post)}%"></b></div></div>
    <p><b>${msg}</b></p>
    ${S.wrong.length ? `<h3>Needs more practice (${S.wrong.length})</h3>` + S.wrong.map(w => `<div class="note"><b>${esc(w.q)}</b><br>Your answer: ${esc(w.chosen)}<br>Correct: <b>${esc(w.correct)}</b><br>${esc(w.why)}${w.again ? `<br><br><i>${rich(w.again)}</i>` : ""}</div>`).join("") : `<p>No incorrect answers in the post-quiz.</p>`}
    <div class="stack"><button class="btn" id="rt">Retry learning (re-read lesson)</button><button class="btn alt" id="nw">Learn another topic</button></div></div>`, 3);
  $("rt").onclick = showLesson;
  $("nw").onclick = () => { $("flow").classList.add("hide"); $("topic").value = ""; renderProgress(); location.hash = "#setup"; $("topic").focus(); };
  renderProgress();
}
</script>
</body>
</html>

    
