from flask import Flask, render_template, request, jsonify
import pandas as pd
import os
import sys
from main_pipeline import recruitment_flow, leave_flow, load_data

app = Flask(__name__)

@app.route('/')
def index():
    # Load job IDs and Request IDs for the dropdowns
    try:
        jobs_df = load_data("jobs.csv")
        job_ids = jobs_df['job_id'].tolist()
        
        requests_df = load_data("leave_requests.csv")
        request_ids = requests_df['request_id'].tolist()
    except Exception as e:
        job_ids = []
        request_ids = []
        print(f"Error loading data: {e}")

    return render_template('index.html', job_ids=job_ids, request_ids=request_ids)

@app.route('/run_recruitment', methods=['POST'])
def run_recruitment():
    job_id = request.form.get('job_id')
    result = recruitment_flow(job_id)
    return jsonify(result)

@app.route('/run_leave', methods=['POST'])
def run_leave():
    req_id = request.form.get('req_id')
    result = leave_flow(req_id)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
