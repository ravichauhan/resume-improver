from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI(title="Resume Improver", version="1.0.0")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class ResumeRequest(BaseModel):
    resume_text: str
    target_role: str


class ResumeResponse(BaseModel):
    improved_resume: str
    summary: str


PROMPT_TEMPLATE = (
    "You are an expert resume editor. Rewrite the content below so it is concise, quantified, and tailored to the given role.\n"
    "Target role: {role}\n"
    "Resume text: {resume}\n"
    "Return the improved resume, then a line starting with 'Summary:' explaining the upgrades."
)


@app.post("/improve", response_model=ResumeResponse)
async def improve_resume(payload: ResumeRequest):
    if not payload.resume_text.strip():
        raise HTTPException(status_code=400, detail="Resume text cannot be empty")
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="Missing OPENAI_API_KEY")

    prompt = PROMPT_TEMPLATE.format(role=payload.target_role.strip(), resume=payload.resume_text.strip())

    try:
        completion = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            temperature=0.4,
        )
    except Exception as exc:  # pragma: no cover
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    content = completion.output[0].content[0].text.strip()
    if "Summary:" in content:
        improved, summary = content.split("Summary:", 1)
        return ResumeResponse(improved_resume=improved.strip(), summary=summary.strip())

    return ResumeResponse(improved_resume=content, summary="Reframed bullets with impact for the target role")


@app.get("/")
async def root():
    return {"message": "POST /improve with {resume_text, target_role}"}
