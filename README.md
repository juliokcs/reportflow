# reportflow

Automated business report generation and distribution platform.

##  Objective

Automate the generation, scheduling and distribution of
business reports through e-mail.

##  Status

MVP — In Development

##  Planned Features

- Scheduled report distribution
- PDF report attachments
- Email delivery
- Delivery history
- Error handling
- Multiple report configurations

##  Technologies

- Python
- FastAPI
- Schedule
- SQLite (planned for delivery history)
- Git

## Running locally

Start the API from the project root:

```powershell
uvicorn app.main:app --reload
```

Start the scheduler from the project root:

```powershell
python -m app.scheduler
```

Run the automated tests:

```powershell
python -m unittest discover -s tests
```
