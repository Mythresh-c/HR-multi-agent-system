import streamlit as st
import pandas as pd
import sys
import os

# Add project root to path so we can import main_pipeline
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main_pipeline import recruitment_flow, leave_flow, load_data

st.set_page_config(page_title="Multi-Agent HR Assistant", layout="wide")

st.title("🤖 Multi-Agent HR Assistant")

tab1, tab2 = st.tabs(["Recruitment Agent", "Leave Management Agent"])

with tab1:
    st.header("Recruitment Workflow")
    
    # Load jobs for dropdown
    try:
        jobs_df = load_data("jobs.csv")
        job_ids = jobs_df['job_id'].tolist()
        
        selected_job_id = st.selectbox("Select Job ID", job_ids)
        
        if st.button("Run Recruitment Pipeline"):
            with st.spinner("Agents are working..."):
                result = recruitment_flow(selected_job_id)
                
                if "error" in result:
                    st.error(result["error"])
                else:
                    # Job Info
                    st.subheader("Job Details")
                    st.json(result['job'])
                    
                    # Candidates
                    st.subheader("Candidate Matches (Agent 1 Output)")
                    matches_df = pd.DataFrame(result['matches'])
                    st.dataframe(matches_df[['candidate_id', 'match_score', 'matched_skills', 'missing_skills']])
                    
                    # Shortlist
                    st.subheader("Shortlist (Agent 2 Output)")
                    shortlist_df = pd.DataFrame(result['shortlist']['shortlist'])
                    st.dataframe(shortlist_df)
                    
                    # Schedule
                    st.subheader("Interview Schedule (Agent 3 Output)")
                    schedule_df = pd.DataFrame(result['schedule']['schedule'])
                    st.dataframe(schedule_df)
                    
    except Exception as e:
        st.error(f"Error loading data or running pipeline: {e}")

with tab2:
    st.header("Leave Management Workflow")
    
    # Load requests for dropdown
    try:
        requests_df = load_data("leave_requests.csv")
        request_ids = requests_df['request_id'].tolist()
        
        selected_req_id = st.selectbox("Select Leave Request ID", request_ids)
        
        if st.button("Evaluate Leave Request"):
            with st.spinner("Agent is evaluating..."):
                result = leave_flow(selected_req_id)
                
                if "error" in result:
                    st.error(result["error"])
                else:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Request Details")
                        st.json(result['request'])
                        
                    with col2:
                        st.subheader("Agent Decision (Agent 4 Output)")
                        decision = result['decision']
                        if decision['approved']:
                            st.success(f"APPROVED")
                        else:
                            st.error(f"REJECTED")
                        
                        st.write(f"**Reason:** {decision['reason']}")
                        st.write(f"**Remaining Days After:** {decision['remaining_days_after']}")
                        
    except Exception as e:
        st.error(f"Error loading data or running pipeline: {e}")
