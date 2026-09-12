import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from app.report_manager import is_pdf_file


REPORT_FILE_PATTERN = re.compile(
    r"^(?P<seller>.+?) "
    r"(?P<report_date>\d{4}-\d{2}-\d{2})"
    r"--(?P<report_number>[12])\.pdf$",
    re.IGNORECASE
)


@dataclass(frozen=True)
class ReportFile:
    seller: str
    report_date: date
    report_number: int
    path: Path

@dataclass(frozen=True)
class ReportPair:
    seller: str
    report_date: date
    sales_pdf: Path
    clients_pdf: Path

def parse_report_file(file_path):
    file_path = Path(file_path)
    match = REPORT_FILE_PATTERN.fullmatch(file_path.name)

    if match is None:
        return None

    try:
        report_date = date.fromisoformat(
            match.group("report_date")
        )

    except ValueError:
        return None

    return ReportFile(
        seller=match.group("seller").strip(),
        report_date=report_date,
        report_number=int(match.group("report_number")),
        path=file_path
    )

def find_report_pairs(directory):
    directory = Path(directory)

    if not directory.is_dir():
        return [], [], []

    grouped_reports = {}
    invalid_files= []

    files= sorted(
        directory.iterdir(),
        key=lambda file: file.name.casefold()
    )

    for file_path in files:
        if file_path.suffix.lower() != ".pdf":
            continue

        if not is_pdf_file(file_path):
            invalid_files.append(file_path)
            continue

        report_file = parse_report_file(file_path)

        if report_file is None:
            invalid_files.append(file_path)
            continue

        key = (
            report_file.seller.casefold(),
            report_file.report_date
        )

        group = grouped_reports.setdefault(key, {})

        if report_file.report_number in group:
            invalid_files.append(file_path)
            continue

        group[report_file.report_number] = report_file

    complete_pairs = []
    incomplete_reports = []

    for group in grouped_reports.values():
        sales_report = group.get(1)
        clients_report = group.get(2)

        if sales_report and clients_report:
            complete_pairs.append(
                ReportPair(
                    seller=sales_report.seller,
                    report_date=sales_report.report_date,
                    sales_pdf=sales_report.path,
                    clients_pdf=clients_report.path
                )
            )

        else:
            incomplete_reports.extend(group.values())

    complete_pairs.sort(
        key=lambda pair: (
            pair.report_date,
            pair.seller.casefold()
        )
    )

    incomplete_reports.sort(
        key=lambda report: (
            report.report_date,
            report.seller.casefold(),
            report.report_number
        )
    )

    return (
        complete_pairs,
        incomplete_reports,
        invalid_files
    )