class Shortlisting_Agent:
    """
    Agent responsible for filtering and ranking candidates.
    """
    def __init__(self):
        pass

    def run(self, match_results: list, config: dict = None) -> dict:
        """
        Filters and ranks candidates based on match scores.
        
        Args:
            match_results: List of match dictionaries from JD_Resume_Parser_Agent.
            config: Dict with 'top_k' and 'min_score'.
            
        Returns:
            dict: Shortlist result.
        """
        if config is None:
            config = {"top_k": 3, "min_score": 0.1}
            
        top_k = config.get("top_k", 3)
        min_score = config.get("min_score", 0.0)
        
        # Filter by min_score
        filtered = [m for m in match_results if m['match_score'] >= min_score]
        
        # Sort by score descending
        sorted_candidates = sorted(filtered, key=lambda x: x['match_score'], reverse=True)
        
        # Take top K
        shortlist = sorted_candidates[:top_k]
        
        # Format output
        shortlist_output = [
            {"candidate_id": m['candidate_id'], "score": m['match_score']}
            for m in shortlist
        ]
        
        job_id = match_results[0]['job_id'] if match_results else "UNKNOWN"
        
        return {
            "job_id": job_id,
            "shortlist": shortlist_output
        }

if __name__ == "__main__":
    agent = Shortlisting_Agent()
    matches = [
        {"job_id": "J1", "candidate_id": "C1", "match_score": 0.8},
        {"job_id": "J1", "candidate_id": "C2", "match_score": 0.4},
        {"job_id": "J1", "candidate_id": "C3", "match_score": 0.9}
    ]
    print(agent.run(matches))
