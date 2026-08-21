import time
import schedule

from report_config import REPORTS
from report_service import send_report


def test_schedule():
    print("Agendamento disparado!")

    send_report(REPORTS[0])

    return schedule.CancelJob


schedule.every(20).seconds.do(test_schedule)

print("ReportFlow Scheduler iniciado.")
print("Aguardando o próximo envio...")


while schedule.get_jobs():
    schedule.run_pending()
    time.sleep(1)


print("Teste finalizado.")