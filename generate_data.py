import pandas as pd
import os
from datetime import datetime, timedelta

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# 1. jobs.csv
jobs_data = [
    {
        "job_id": "JOB-001",
        "title": "Senior Python Developer",
        "description": "We are looking for a senior python developer with experience in AI and web frameworks.",
        "required_skills": "Python,AI,Django,FastAPI,SQL"
    },
    {
        "job_id": "JOB-002",
        "title": "Data Scientist",
        "description": "Join our data team to build predictive models.",
        "required_skills": "Python,Pandas,Scikit-Learn,Machine Learning,Statistics"
    },
    {
        "job_id": "JOB-003",
        "title": "Frontend Engineer",
        "description": "Build beautiful UIs with React.",
        "required_skills": "React,JavaScript,CSS,HTML,TypeScript"
    }
]
pd.DataFrame(jobs_data).to_csv(os.path.join(DATA_DIR, "jobs.csv"), index=False)
print("Generated jobs.csv")

# 2. resumes.csv
resumes_data = [
    {
        "candidate_id": "CAND-001",
        "name": "Alice Smith",
        "skills": "Python,AI,FastAPI,Docker",
        "years_experience": 5,
        "resume_text": "Experienced Python developer with a focus on AI agents and backend systems using FastAPI."
    },
    {
        "candidate_id": "CAND-002",
        "name": "Bob Jones",
        "skills": "Java,Spring,SQL",
        "years_experience": 8,
        "resume_text": "Senior Java developer with enterprise experience."
    },
    {
        "candidate_id": "CAND-003",
        "name": "Charlie Brown",
        "skills": "Python,Pandas,Scikit-Learn,Statistics",
        "years_experience": 3,
        "resume_text": "Data scientist with a passion for machine learning and statistical analysis."
    },
    {
        "candidate_id": "CAND-004",
        "name": "Diana Prince",
        "skills": "React,JavaScript,CSS",
        "years_experience": 4,
        "resume_text": "Frontend developer specializing in React and modern UI libraries."
    },
    {
        "candidate_id": "CAND-005",
        "name": "Eve Polastri",
        "skills": "Python,Django,SQL,AWS",
        "years_experience": 6,
        "resume_text": "Full stack python developer with cloud experience."
    }
]
pd.DataFrame(resumes_data).to_csv(os.path.join(DATA_DIR, "resumes.csv"), index=False)
print("Generated resumes.csv")

# 3. leave_requests.csv
leave_data = [
    {
        "request_id": "REQ-001",
        "employee_id": "EMP-101",
        "name": "John Doe",
        "remaining_days": 10,
        "requested_start": "2023-12-01",
        "requested_end": "2023-12-05", # 5 days
        "reason": "Vacation"
    },
    {
        "request_id": "REQ-002",
        "employee_id": "EMP-102",
        "name": "Jane Roe",
        "remaining_days": 2,
        "requested_start": "2023-11-20",
        "requested_end": "2023-11-25", # 6 days (should reject)
        "reason": "Family event"
    },
    {
        "request_id": "REQ-003",
        "employee_id": "EMP-103",
        "name": "Sam Smith",
        "remaining_days": 5,
        "requested_start": "2023-12-10",
        "requested_end": "2023-12-10", # 1 day
        "reason": "Sick leave"
    }
]
pd.DataFrame(leave_data).to_csv(os.path.join(DATA_DIR, "leave_requests.csv"), index=False)
print("Generated leave_requests.csv")

# 4. availability.csv
slots_data = []
base_time = datetime.now().replace(hour=9, minute=0, second=0, microsecond=0) + timedelta(days=1)
for i in range(10):
    slot_time = base_time + timedelta(hours=i)
    if slot_time.hour >= 17: # Skip after 5 PM
        base_time += timedelta(days=1)
        slot_time = base_time + timedelta(hours=i % 8) # Reset to morning next day roughly
        
    slots_data.append({
        "slot_id": f"SLOT-{i+1:03d}",
        "datetime_slot": slot_time.strftime("%Y-%m-%d %H:%M"),
        "is_booked": False
    })

pd.DataFrame(slots_data).to_csv(os.path.join(DATA_DIR, "availability.csv"), index=False)
print("Generated availability.csv")
