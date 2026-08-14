from fastapi import FastAPI

app = FastAPI(
    title="AI Resume Tailor",
    description="Open-source AI toolkit for generating job-tailored resumes.",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}