from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORTS_FOLDER = PROJECT_ROOT / "reports"

SAMPLE_REPORTS = [
    {
        "filename": "vendas.pdf",
        "title": "Relatório de Vendas",
        "items": [
            ("Período", "Agosto de 2026"),
            ("Faturamento demonstrativo", "R$ 125.000,00"),
            ("Pedidos demonstrativos", "84"),
            ("Ticket médio demonstrativo", "R$ 1.488,10")
        ]
    },
    {
        "filename": "carga.pdf",
        "title": "Relatório de Carga",
        "items": [
            ("Período", "Semana 34 de 2026"),
            ("Cargas programadas", "18"),
            ("Cargas concluídas", "15"),
            ("Cargas pendentes", "3")
        ]
    },
    {
        "filename": "teste.pdf",
        "title": "Relatório de Teste",
        "items": [
            ("Aplicação", "ReportFlow"),
            ("Ambiente", "Demonstração"),
            ("Finalidade", "Validar envio de PDF"),
            ("Conteúdo", "Dados totalmente fictícios")
        ]
    }
]


def create_sample_report(report):
    file_path = REPORTS_FOLDER / report["filename"]
    pdf = canvas.Canvas(str(file_path), pagesize=A4)

    width, height = A4

    pdf.setTitle(report["title"])
    pdf.setAuthor("ReportFlow")

    pdf.setFillColor(colors.HexColor("#17324D"))
    pdf.rect(0, height - 120, width, 120, fill=True, stroke=False)

    pdf.setFillColor(colors.white)
    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(50, height - 65, "ReportFlow")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(
        50,
        height - 90,
        "AMBIENTE DE DEMONSTRAÇÃO - DADOS FICTÍCIOS"
    )

    pdf.setFillColor(colors.HexColor("#17324D"))
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, height - 170, report["title"])

    pdf.setStrokeColor(colors.HexColor("#D7DEE5"))

    y_position = height - 225

    for label, value in report["items"]:
        pdf.setFillColor(colors.HexColor("#52606D"))
        pdf.setFont("Helvetica", 11)
        pdf.drawString(55, y_position, label)

        pdf.setFillColor(colors.HexColor("#17324D"))
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawRightString(width - 55, y_position, value)

        pdf.line(
            55,
            y_position - 12,
            width - 55,
            y_position - 12
        )

        y_position -= 48

    pdf.setFillColor(colors.HexColor("#6B7785"))
    pdf.setFont("Helvetica", 9)
    pdf.drawCentredString(
        width / 2,
        40,
        "Documento fictício para demonstração. Não contém dados reais."
    )

    pdf.save()

    print("PDF criado:", file_path.name)


def main():
    REPORTS_FOLDER.mkdir(exist_ok=True)

    for report in SAMPLE_REPORTS:
        create_sample_report(report)


if __name__ == "__main__":
    main()