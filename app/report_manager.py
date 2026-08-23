from pathlib import Path


PDF_SIGNATURE = b"%PDF-"


def is_pdf_file(file_path):
    file_path = Path(file_path)

    if not file_path.is_file():
        return False

    if file_path.suffix.lower() != ".pdf":
        return False

    if file_path.stat().st_size == 0:
        return False

    with file_path.open("rb") as file:
        signature = file.read(len(PDF_SIGNATURE))

    return signature == PDF_SIGNATURE


def find_reports():
    reports_folder = Path("reports")
    reports = []

    if not reports_folder.is_dir():
        return reports

    for file in reports_folder.iterdir():
        if is_pdf_file(file):
            reports.append(file)

    return reports