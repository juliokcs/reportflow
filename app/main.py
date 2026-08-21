from fastapi import FastAPI

from app.report_manager import find_reports
from app.database import get_history

app = FastAPI()


@app.get("/")
def home():
    return {"message": "ReportFlow Funcionando"}

@app.get("/status")
def status():
    return {"online": True}

@app.get("/about")
def about():
    return {"name": "ReportFlow",
            "Version": "0.1"}

@app.get("/reports")
def reports():
    reports = find_reports()

    result = []

    for report in reports:
        result.append({"name": report.name})

    return result

@app.get("/history")
def history():
    return get_history()