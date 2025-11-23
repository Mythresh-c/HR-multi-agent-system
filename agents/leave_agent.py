from datetime import datetime

class Leave_Request_Agent:
    """
    Agent responsible for processing leave requests.
    """
    def __init__(self):
        pass

    def run(self, leave_request: dict) -> dict:
        """
        Approves or rejects leave based on remaining days.
        
        Args:
            leave_request: Dict with 'employee_id', 'remaining_days', 'requested_start', 'requested_end'.
            
        Returns:
            dict: Decision result.
        """
        emp_id = leave_request.get('employee_id')
        remaining = leave_request.get('remaining_days', 0)
        start_str = leave_request.get('requested_start')
        end_str = leave_request.get('requested_end')
        
        try:
            start_date = datetime.strptime(start_str, "%Y-%m-%d")
            end_date = datetime.strptime(end_str, "%Y-%m-%d")
            
            # Calculate duration (inclusive)
            duration = (end_date - start_date).days + 1
            
            if duration <= 0:
                return {
                    "employee_id": emp_id,
                    "approved": False,
                    "reason": "End date must be after start date.",
                    "remaining_days_after": remaining
                }
                
            if duration > remaining:
                return {
                    "employee_id": emp_id,
                    "approved": False,
                    "reason": f"Insufficient leave balance. Requested {duration} days, but only {remaining} remaining.",
                    "remaining_days_after": remaining
                }
            
            # Approve
            return {
                "employee_id": emp_id,
                "approved": True,
                "reason": "Approved.",
                "remaining_days_after": remaining - duration
            }
            
        except ValueError:
             return {
                "employee_id": emp_id,
                "approved": False,
                "reason": "Invalid date format.",
                "remaining_days_after": remaining
            }

if __name__ == "__main__":
    agent = Leave_Request_Agent()
    req = {
        "employee_id": "E1",
        "remaining_days": 5,
        "requested_start": "2023-10-01",
        "requested_end": "2023-10-03"
    }
    print(agent.run(req))
