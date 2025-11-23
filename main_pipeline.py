import pandas as pd
import os
import json
from agents.jd_resume_agent import JD_Resume_Parser_Agent
from agents.shortlisting_agent import Shortlisting_Agent
from agents.scheduler_agent import Interview_Scheduler_Agent
from agents.leave_agent import Leave_Request_Agent

DATA_DIR = "data"

def load_data(filename):
    path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"{filename} not found in {DATA_DIR}")
    return pd.read_csv(path)

def recruitment_flow(job_id: str) -> dict:
    print(f"--- Starting Recruitment Flow for Job: {job_id} ---")
    
    # 1. Load Data
    jobs_df = load_data("jobs.csv")
    resumes_df = load_data("resumes.csv")
    availability_df = load_data("availability.csv")
    
    # Get specific job
    job = jobs_df[jobs_df['job_id'] == job_id].to_dict('records')
    if not job:
        return {"error": f"Job {job_id} not found"}
    job = job[0]
    
    candidates = resumes_df.to_dict('records')
    availability = availability_df.to_dict('records')
    
    # 2. Match Candidates (Agent 1)
    print("Running JD_Resume_Parser_Agent...")
    parser_agent = JD_Resume_Parser_Agent()
    match_results = []
    for candidate in candidates:
        match = parser_agent.run(job, candidate)
        match_results.append(match)
        print(f"  Matched {candidate['candidate_id']}: Score {match['match_score']:.2f}")
        
    # 3. Shortlist (Agent 2)
    print("Running Shortlisting_Agent...")
    shortlist_agent = Shortlisting_Agent()
    shortlist_result = shortlist_agent.run(match_results, config={"top_k": 3, "min_score": 0.1})
    print(f"  Shortlisted {len(shortlist_result['shortlist'])} candidates")
    
    # 4. Schedule (Agent 3)
    print("Running Interview_Scheduler_Agent...")
    scheduler_agent = Interview_Scheduler_Agent()
    schedule_result = scheduler_agent.run(shortlist_result, availability)
    print("  Scheduling complete")
    
    return {
        "job": job,
        "matches": match_results,
        "shortlist": shortlist_result,
        "schedule": schedule_result
    }

def leave_flow(request_id: str) -> dict:
    print(f"--- Starting Leave Flow for Request: {request_id} ---")
    
    # 1. Load Data
    leave_requests_df = load_data("leave_requests.csv")
    
    # Get specific request
    request = leave_requests_df[leave_requests_df['request_id'] == request_id].to_dict('records')
    if not request:
        return {"error": f"Request {request_id} not found"}
    request = request[0]
    
    # 2. Process Request (Agent 4)
    print("Running Leave_Request_Agent...")
    leave_agent = Leave_Request_Agent()
    decision = leave_agent.run(request)
    
    print(f"  Decision: {'Approved' if decision['approved'] else 'Rejected'}")
    print(f"  Reason: {decision['reason']}")
    
    return {
        "request": request,
        "decision": decision
    }

if __name__ == "__main__":
    # Test runs
    print(json.dumps(recruitment_flow("JOB-001"), indent=2))
    print("\n" + "="*30 + "\n")
    print(json.dumps(leave_flow("REQ-001"), indent=2))
