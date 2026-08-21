import unittest

import schedule

from app.report_config import REPORTS
from app.scheduler import setup_schedules


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        schedule.clear()

    def tearDown(self):
        schedule.clear()

    def test_setup_schedules_registers_all_configured_reports(self):
        setup_schedules()

        jobs = schedule.get_jobs()

        self.assertEqual(len(jobs), len(REPORTS))
        self.assertEqual(jobs[0].unit, "days")
        self.assertEqual(jobs[1].unit, "weeks")
        self.assertEqual(jobs[1].start_day, "friday")


if __name__ == "__main__":
    unittest.main()
