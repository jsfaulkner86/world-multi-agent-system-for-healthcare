# Contributing to W.O.R.L.D.

Thanks for helping. Experience with clinical triage, decision support, compliance or EHR documentation workflows is as valuable here as code.

## Getting started

```bash
git clone https://github.com/jsfaulkner86/world-multi-agent-system-for-healthcare.git
cd world-multi-agent-system-for-healthcare
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your own keys; never commit .env
OPENAI_API_KEY=placeholder pytest -q   # tests mock LLM and FHIR calls; settings just need a value
```

## Guidelines

- **No PHI, ever.** Payloads, fixtures, logs and screenshots must be synthetic. Use public vendor sandboxes only.
- **No secrets.** Keys, client IDs and private keys stay in `.env`, which git ignores.
- **One concern per pull request**, with tests for any behavior change. `pytest -q` must pass.
- **Explain the clinical context** when you add or change an agent: which real-world workflow it maps to.
- **Note the change** in [CHANGELOG.md](CHANGELOG.md) under *Unreleased*.

## Issues

Use the issue forms for bugs and feature requests. Report security problems privately: see [SECURITY.md](SECURITY.md).

By taking part you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
