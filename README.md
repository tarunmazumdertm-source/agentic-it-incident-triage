# Agentic IT Incident Triage

**Type:** Educational portfolio prototype | **Business owner:** IT operations / incident manager

**Independent AI-assisted portfolio prototype.** Uses fictional or synthetic data; not a deployed commercial system or a claim of prior client work.

## Business problem

Reduce manually gathering incident, service and runbook information before escalation.

## Data and scope

Three fictional incidents, service status and runbook records, plus unknown incident ID.

## Architecture and implementation

A bounded read-only tool loop uses a deterministic planner offline or an optional local LLM. Allowlist, ordering, duplicate checks and max three steps enforce safety.

```
Incident → Planner → Allowlisted simulated tools → Evidence → Proposed action → Human approval
```

Source: [incident_agent.py](incident_agent.py)

## Run

From this repository root (Python 3.10+):

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run and test:

```bash
python run.py
python -m unittest -v
```

After configuring an installed local Ollama model (see Optional local LLM below):

```bash
python run.py --llm
```

The standard run uses the offline baseline and does not invoke an LLM.

## Evaluation

Offline routed 3/3 and escalated unknown incident; zero real actions. Mocked malicious tool plan blocked; no real LLM integration tested.

These results reflect simulated inputs only, not a production benchmark.

## Decision support and limitations

Return a proposed escalation and human approval state, never execute a change.

## Path to production

Integrate authorized read-only monitoring, incident management identity controls, policy checks, trace review and realistic evaluation.

## Business impact and success measures

Track correct routing, investigation time, safe escalation and zero unauthorized actions.

These are proposed business KPIs, not measured commercial outcomes.

## Evaluation artifact

See [sample-results.json](sample-results.json) for the actual offline demo output. Metrics reflect the generated data only.

## Optional interactive demo

```bash
pip install -r requirements-ui.txt
streamlit run app.py
```

The Streamlit interface is provided for local use and was not runtime-tested.

## Optional local LLM

Install and run Ollama separately, with an instruction-following model already downloaded. Set its exact model tag:

```bash
export AI_LAB_OLLAMA_MODEL="YOUR_INSTALLED_MODEL_TAG"
python run.py --llm
```

This requires a local Ollama server on localhost. No external API or credentials. Offline fallback and mocked validation were tested; real LLM integration was not tested.

## Files

- `incident_agent.py`: model or workflow and synthetic fixtures
- `common.py`: shared helper functions
- `run.py`: standalone command-line demo
- `test_project.py`: automated validation
- `app.py`: optional Streamlit interface
- `sample-results.json`: reproducible offline evaluation
