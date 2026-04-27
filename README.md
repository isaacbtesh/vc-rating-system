# VC Rating System

**Paste a startup's team, idea, and investor info — get back a GPT-generated 1-10 rating, success-chance percentage, and a structured strengths/weaknesses/risks breakdown.**

<!-- TODO: hero screenshot -->
<!-- ![VC Rating System](docs/hero.png) -->

## Why I built it

I work in venture, and the early-stage triage question is always the same: _given what I know about the team, the idea, and who's already invested, is this worth a deeper look?_ I built this in **September 2024** as a quick experiment — could a single GPT call produce a useful first-pass rating that's at least directionally correct? The answer is "surprisingly yes," especially when you're sifting through a long inbound list and want a structured opinion before you spend an hour on diligence.

The original implementation used `text-davinci-002` (now deprecated). I've since updated this public release to use the modern OpenAI SDK and `gpt-4o-mini`.

## What it does

- **Single-page form** — three text boxes (team, idea, investors)
- **Structured GPT output** — rating 1-10, success chance %, bulleted strengths/weaknesses/risks
- **Cheap to run** — uses `gpt-4o-mini`, so each rating costs a fraction of a cent

## Tech

Python 3 · Flask · OpenAI API (`openai>=1.0`)

## Run locally

```bash
git clone https://github.com/isaacbtesh/vc-rating-system
cd vc-rating-system
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add your own OPENAI_API_KEY
python app.py
# Open http://127.0.0.1:5051
```

You'll need your own OpenAI API key (get one at <https://platform.openai.com/api-keys>).

## Caveats

This is an experiment, not a substitute for diligence. GPT will happily rate a startup it knows nothing about. Use it as a structured first-pass prompt, not a decision-maker.

Originally built September 2024.
