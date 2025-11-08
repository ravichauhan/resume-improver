# Resume Improver

FastAPI microservice that rewrites resume snippets with quantified, role-aligned achievements powered by OpenAI.

## Features
- `/improve` endpoint upgrades text based on a target role.
- Responds with both the polished resume copy and an explanation summary.
- Minimal configuration: single Python file plus requirements.

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-your-key
uvicorn app:app --reload
```

## Example
Request:
```bash
curl -X POST http://127.0.0.1:8000/improve \
  -H "Content-Type: application/json" \
  -d '{
        "resume_text": "Managed social media accounts and helped marketing.",
        "target_role": "Senior Marketing Manager"
      }'
```
Response:
```json
{
  "improved_resume": "Directed paid + organic social programs reaching 1.2M users and lifted marketing-sourced pipeline by 18% through tight sales partnerships.",
  "summary": "Clarified ownership, quantified reach, and matched voice to a senior-level role."
}
```

## Future Ideas
- Batch endpoint to refresh entire resumes in one call.
- Tone presets (startup, enterprise, academic) for stylistic control.
- Optional ATS keyword suggestions tailored to the role.
