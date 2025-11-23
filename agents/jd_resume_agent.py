import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class JD_Resume_Parser_Agent:
    """
    Agent responsible for matching a job description to a resume.
    """
    def __init__(self):
        pass

    def run(self, job_data: dict, resume_data: dict) -> dict:
        """
        Parses JD and resume, computes match score, and identifies skills.
        
        Args:
            job_data: Dict containing 'job_id', 'description', 'required_skills'
            resume_data: Dict containing 'candidate_id', 'resume_text', 'skills'
            
        Returns:
            dict: Match result containing scores and skill analysis.
        """
        job_text = f"{job_data.get('title', '')} {job_data.get('description', '')} {job_data.get('required_skills', '')}"
        resume_text = f"{resume_data.get('resume_text', '')} {resume_data.get('skills', '')}"
        
        # 1. Compute Match Score using TF-IDF and Cosine Similarity
        documents = [job_text, resume_text]
        tfidf = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf.fit_transform(documents)
        score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        
        # 2. Skill Analysis
        job_skills = set([s.strip().lower() for s in job_data.get('required_skills', '').split(',') if s.strip()])
        resume_skills = set([s.strip().lower() for s in resume_data.get('skills', '').split(',') if s.strip()])
        
        matched_skills = list(job_skills.intersection(resume_skills))
        missing_skills = list(job_skills.difference(resume_skills))
        
        return {
            "job_id": job_data.get('job_id'),
            "candidate_id": resume_data.get('candidate_id'),
            "match_score": float(score),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills
        }

if __name__ == "__main__":
    # Test
    agent = JD_Resume_Parser_Agent()
    job = {"job_id": "J1", "description": "Python dev", "required_skills": "Python, SQL"}
    resume = {"candidate_id": "C1", "resume_text": "I know Python", "skills": "Python"}
    print(json.dumps(agent.run(job, resume), indent=2))
