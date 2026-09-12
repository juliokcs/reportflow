import argparse
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from app.report_pairing import (
    ReportFile,
    ReportPair,
    find_report_pairs
)

@dataclass(frozen=True)
class MonthlyRunPlan:
    report_date: date
    report_pairs: tuple[ReportPair, ...]
    incomplete_reports: tuple[ReportFile, ...]
    invalid_files: tuple[Path, ...]

    @property
    def is_ready(self):
        return(
            bool(self.report_pairs)
            and not self.incomplete_reports
            and not self.invalid_files
        )


def prepare_monthly_run(reports_directory, report_date):
    pairs, incomplete, invalid = find_report_pairs(
        reports_directory
    )

    report_pairs = tuple(
        pair
        for pair in pairs
        if pair.report_date == report_date
    )

    incomplete_reports = tuple(
        report
        for report in incomplete
        if report.report_date == report_date
    )

    return MonthlyRunPlan(
        report_date=report_date,
        report_pairs=report_pairs,
        incomplete_reports=incomplete_reports,
        invalid_files=tuple(invalid)
    )


def run_monthly_dry_run(reports_directory, report_date):
    plan = prepare_monthly_run(
        reports_directory,
        report_date
    )

    print(f"\nSimulação mensal: {report_date.isoformat()}")
    print(f"Pares completos: {len(plan.report_pairs)}")
    print(
        "Relatórios incompletos: "
        f"{len(plan.incomplete_reports)}"
    )
    print(f"Arquivos inválidos: {len(plan.invalid_files)}")

    for report in plan.incomplete_reports:
        missing_number = (
            2 if report.report_number == 1 else 1
        )

        print(
            f"- {report.seller}: "
            f"existe --{report.report_number}, "
            f"mas falta --{missing_number}"
        )

    for file_path in plan.invalid_files:
         print(f"- Arquivo inválido: {file_path.name}")

    if not plan.is_ready:
        print(
            "\nSIMULAÇÃO BLOQUEADA: "
            "nenhum e-mail seria enviado."
        )
        return False

    print("\nEnvios que seriam preparados:")

    for pair in plan.report_pairs:
        print(f"- Vendedor: {pair.seller}")
        print(f"  PDF 1: {pair.sales_pdf.name}")
        print(f"  PDF 2: {pair.clients_pdf.name}")

    print(
        "\nSIMULAÇÃO APROVADA: "
        "todos os pares estão completos."
    )

    return True


def main():
    parser = argparse.ArgumentParser(
        description="Simula o processamento mensal do ReportFlow."
    )

    parser.add_argument(
        "--reports-dir",
        default="runtime/pending",
        help="Pasta que contém os PDFs pendentes."
    )

    parser.add_argument(
        "--date",
        required=True,
        dest="report_date",
        help="Data dos relatórios no formato AAAA-MM-DD."
    )

    arguments = parser.parse_args()

    try:
        report_date = date.fromisoformat(
            arguments.report_date
        )
    except ValueError:
        parser.error(
            "A data deve estar no formato AAAA-MM-DD."
        )

    ready = run_monthly_dry_run(
        arguments.reports_dir,
        report_date
    )

    return 0 if ready else 1


if __name__ == "__main__":
    raise SystemExit(main())