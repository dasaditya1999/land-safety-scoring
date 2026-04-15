from fastapi import FastAPI, UploadFile, File

app = FastAPI()

@app.post("/analyze/")
async def analyze(file: UploadFile = File(...)):
    content = await file.read()
    html = content.decode("utf-8")

    parsed = parse_bhulekh_html(html)
    risk = risk_engine(parsed)

    return {
        "data": parsed,
        "risk": risk
    }