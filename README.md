# 🏅 Promotion Possibility Analyzer

> **Tired of decoding manager lingo?**
> This is a semi‑serious tool that analyzes conversations with your manager and estimates *promotion signals* based on tone, timing, and intent.

Built from my own **horrific experiences** of hearing:

* “Great work”
* “High confidence”
* “Next quarter”
* “Not now”

…and then watching **nothing happen**.

This project sits somewhere between humor and honest pattern recognition.

---

## 😵 Why This Exists

Managers speak English — but with a different compiler.

Humans intuitively understand that:

* *Praise without timing* is cheap
* *Optimism with delay* is usually a soft no
* *Ownership now* matters more than *hope later*

This tool tries to make those unspoken signals **explicit**.

---

## 🧠 What the Tool Does

* Analyzes **manager messages only**
* Looks at:

    * Language tone (warmth vs distance)
    * Future vs delay wording
    * Deflection patterns
    * Structural signals (message length, engagement)
* Produces:

    * A **Career Momentum Score** (0–100)
    * A breakdown of *why* the score exists

It does **not** predict HR decisions.
It only reads language patterns.

---

## ⚠️ Very Important Disclaimer

* This tool **may not be accurate**
* This tool is **not HR advice**
* This tool is **not career guidance**
* This tool is **definitely not a promise of promotion**

It is pattern recognition, built from lived experience and cynicism.

❌ Do NOT paste:

* Sensitive company data
* Confidential conversations
* Anything you wouldn’t want logged

---

## 🧪 Example

**Input:**

```
Manager: I give you high confidence. You have a chance in next quarters.
Manager: Somewhere down the lane — not now.
```

**Human interpretation:**

> “You’re valued. You’re delayed. Don’t expect movement soon.”

**Tool output:**

* Low–moderate momentum
* Strong delay signals
* Optimism capped due to timing language

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Rule‑based NLP (phrase + structure analysis)
* Explainable scoring (no black box)

LLMs can be added later — but the core logic is intentionally transparent.

---

## 🎯 Project Philosophy

> **Optimism without commitment is not momentum.**

Timing beats tone.

---

## 🚀 Running Locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install streamlit
streamlit run app.py
```

---

## 🧩 Future Ideas

* “False hope detected” label
* Manager archetype detection (Coach / Gatekeeper / Bureaucrat)
* Suggestions for *what to say next time*
* Conversation trend analysis

---

## 🧠 Final Note

This tool exists because many of us have been:

* Praised
* Delayed
* Reassured
* Forgotten

If it makes you feel *less crazy*, it’s doing its job.
