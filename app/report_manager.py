from pathlib import Path


def find_reports():
    reports_folder = Path("reports")
    reports = []

    for file in reports_folder.iterdir():
        if file.suffix == ".pdf":
            reports.append(file)

    return reports


reports = find_reports()

for report in reports:
    print("Relatório encontrado:", report.name)