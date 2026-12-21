
import pandas as pd


class CareerMatcher:

    def __init__(self):

        self.jobs = pd.read_csv("data/jobs.csv")

        self.skills = pd.read_csv("data/skills.csv")

        self.mapping = pd.read_csv(
            "data/career_skills.csv"
        )

    def recommend_careers(self, user_skills):

        user_skills = {
            skill.strip().lower()
            for skill in user_skills
        }

        results = []

        for _, job in self.jobs.iterrows():

            job_id = job["job_id"]

            required = self.mapping[
                self.mapping["job_id"] == job_id
            ]

            required_skills = required[
                "skill_name"
            ].str.lower().tolist()

            if not required_skills:
                continue

            matched = [
                skill
                for skill in required_skills
                if skill in user_skills
            ]

            score = (
                len(matched) /
                len(required_skills)
            ) * 100

            results.append({
                "Career": job["job_title"],
                "Match Percentage": round(score, 2),
                "Matched Skills": matched,
                "Missing Skills": [
                    skill for skill in required_skills
                    if skill not in user_skills
                ]
            })

        results = sorted(
            results,
            key=lambda x: x["Match Percentage"],
            reverse=True
        )

        return results[:10]
