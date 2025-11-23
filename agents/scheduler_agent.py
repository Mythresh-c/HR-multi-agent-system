class Interview_Scheduler_Agent:
    """
    Agent responsible for scheduling interviews.
    """
    def __init__(self):
        pass

    def run(self, shortlist_data: dict, availability: list) -> dict:
        """
        Assigns interview slots to shortlisted candidates.
        
        Args:
            shortlist_data: Dict containing 'job_id' and 'shortlist' (list of candidates).
            availability: List of dicts with 'slot_id', 'datetime_slot', 'is_booked'.
            
        Returns:
            dict: Schedule result.
        """
        job_id = shortlist_data.get('job_id')
        candidates = shortlist_data.get('shortlist', [])
        
        schedule = []
        
        # Simple greedy scheduling: assign first available slot to next candidate
        # In a real system, we'd update the availability DB, but here we just simulate it in memory for the run
        available_slots = [s for s in availability if not s['is_booked']]
        
        for i, candidate in enumerate(candidates):
            if i < len(available_slots):
                slot = available_slots[i]
                schedule.append({
                    "candidate_id": candidate['candidate_id'],
                    "slot": slot['datetime_slot'],
                    "slot_id": slot['slot_id']
                })
                # Mark as booked locally for this run (doesn't persist to CSV here, 
                # but in a real app it would)
                slot['is_booked'] = True
            else:
                schedule.append({
                    "candidate_id": candidate['candidate_id'],
                    "slot": "NO_SLOT_AVAILABLE",
                    "slot_id": None
                })
                
        return {
            "job_id": job_id,
            "schedule": schedule
        }

if __name__ == "__main__":
    agent = Interview_Scheduler_Agent()
    shortlist = {
        "job_id": "J1",
        "shortlist": [{"candidate_id": "C1"}, {"candidate_id": "C3"}]
    }
    slots = [
        {"slot_id": "S1", "datetime_slot": "2023-10-27 10:00", "is_booked": False},
        {"slot_id": "S2", "datetime_slot": "2023-10-27 11:00", "is_booked": True},
        {"slot_id": "S3", "datetime_slot": "2023-10-27 12:00", "is_booked": False}
    ]
    print(agent.run(shortlist, slots))
