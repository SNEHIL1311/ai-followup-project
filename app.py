from fastapi import FastAPI
from models import Lead
from database import leads

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Server is running"}


# Adding Lead
@app.post("/add-lead")
def add_lead(lead: Lead):
    leads.append(lead)
    return {"message": "Lead added successfully"}


#view all leads
@app.get("/leads")
def get_leads():
    return leads