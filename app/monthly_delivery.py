from dataclasses import dataclass

from app.delivery_plan import (
    DeliveryPlan,
    build_delivery_plan
)
from app.monthly_workflow import (
    MonthlyRunPlan,
    prepare_monthly_run
)


@dataclass(frozen=True)
class MonthlyDeliveryPlan:
    file_plan: MonthlyRunPlan
    delivery_plan: DeliveryPlan | None

    @property
    def is_ready(self):
        return (
            self.file_plan.is_ready
            and self.delivery_plan is not None
            and self.delivery_plan.is_ready
        )


def prepare_monthly_delivery(
    reports_directory,
    report_date,
    recipients
):
    file_plan = prepare_monthly_run(
        reports_directory,
        report_date
    )

    if not file_plan.is_ready:
        return MonthlyDeliveryPlan(
            file_plan=file_plan,
            delivery_plan=None
        )

    delivery_plan = build_delivery_plan(
        file_plan.report_pairs,
        recipients
    )

    return MonthlyDeliveryPlan(
        file_plan=file_plan,
        delivery_plan=delivery_plan
    )


def run_monthly_delivery_dry_run(
    reports_directory,
    report_date,
    recipients
):
    plan = prepare_monthly_delivery(
        reports_directory,
        report_date,
        recipients
    )

    print(
        f"\nSimulação de entrega: "
        f"{report_date.isoformat()}"
    )

    print(
        f"Pares completos: "
        f"{len(plan.file_plan.report_pairs)}"
    )

    if not plan.file_plan.is_ready:
        print(
            "\nBLOQUEADO NA VALIDAÇÃO DOS ARQUIVOS."
        )

        for report in (
            plan.file_plan.incomplete_reports
        ):
            missing_number = (
                2 if report.report_number == 1 else 1
            )

            print(
                f"- {report.seller}: "
                f"falta o relatório --{missing_number}"
            )

        for file_path in plan.file_plan.invalid_files:
            print(
                f"- Arquivo inválido: {file_path.name}"
            )

        return False

    delivery_plan = plan.delivery_plan

    if not delivery_plan.is_ready:
        print(
            "\nBLOQUEADO NA VALIDAÇÃO "
            "DOS DESTINATÁRIOS."
        )

        for error in delivery_plan.errors:
            print(f"- {error}")

        return False

    print("\nE-mails que seriam preparados:")

    for delivery in delivery_plan.deliveries:
        print(f"- Vendedor: {delivery.seller}")
        print(f"  Destinatário: {delivery.recipient}")
        print(f"  Assunto: {delivery.subject}")

        for attachment in delivery.attachments:
            print(f"  Anexo: {attachment.name}")

    print(
        "\nSIMULAÇÃO APROVADA: "
        "nenhum e-mail foi enviado."
    )

    return True