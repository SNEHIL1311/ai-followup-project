import time
from datetime import datetime, timedelta
from database import leads
from ai_service import generate_followup
from models import Lead

leads.append(
    Lead(
        name="Test User",
        phone="1234567890",
        query="refund",
        created_at=datetime.now()
    )
)


def run_scheduler():
    while True:
        now = datetime.now()

        for lead in leads:

            if not lead.last_followup or (now - lead.last_followup > timedelta(minutes=1)):

                message = generate_followup(lead.query)

                print(f"\n📩 Sending to {lead.name}: {message}")
                
                lead.last_followup = now
        time.sleep(5)

run_scheduler()
