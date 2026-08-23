from pathlib import Path

from fastapi import FastAPI

from app.database import get_history
from app.report_config import REPORTS
from app.report_manager import is_pdf_file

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
    result = []

    for report in REPORTS:
        file_path = Path("reports") / report["file"]

        result.append(
            {
                "id": report["id"],
                "name": report["name"],
                "file": report["file"],
                "available": is_pdf_file(file_path),
                "frequency": report["frequency"],
                "day": report.get("day"),
                "time": report.get("time")
            }
        )

    return result

@app.get("/history")
def history():
    return get_history()