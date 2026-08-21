import time
import schedule

from app.report_config import REPORTS
from app.report_service import send_report


def schedule_report(report):
    frequency = report["frequency"]
    report_time = report["time"]

    if frequency == "daily":
        schedule.every().day.at(report_time).do(
            send_report,
            report
        )

        print(
            f'Agendado: {report["name"]} '
            f'todos os dias às {report_time}'
        )

    elif frequency == "weekly":
        day = report["day"]

        if day == "monday":
            job = schedule.every().monday
        elif day == "tuesday":
            job = schedule.every().tuesday
        elif day == "wednesday":
            job = schedule.every().wednesday
        elif day == "thursday":
            job = schedule.every().thursday
        elif day == "friday":
            job = schedule.every().friday
        elif day == "saturday":
            job = schedule.every().saturday
        elif day == "sunday":
            job = schedule.every().sunday
        else:
            print("Dia inválido:", day)
            return

        job.at(report_time).do(
            send_report,
            report
        )

        print(
            f'Agendado: {report["name"]} '
            f'{day} às {report_time}'
        )

    else:
        print("Frequência inválida:", frequency)


def setup_schedules():
    for report in REPORTS:
        schedule_report(report)


def main():
    setup_schedules()

    print("\nReportFlow Scheduler iniciado.")
    print("Aguardando os próximos envios...\n")

    while True:
        schedule.run_pending()
        time.sleep(1)


if __name__ == "__main__":
    main()
