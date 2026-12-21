
from modules.career_matching import CareerMatcher

matcher = CareerMatcher()

user_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Statistics",
    "Excel",
    "Problem Solving",
    "Communication"
]

recommendations = matcher.recommend_careers(
    user_skills
)

print("\n===== CAREER RECOMMENDATIONS =====\n")

for career in recommendations:

    print("Career:", career["Career"])

    print(
        "Match:",
        career["Match Percentage"],
        "%"
    )

    print(
        "Matched Skills:",
        career["Matched Skills"]
    )

    print(
        "Missing Skills:",
        career["Missing Skills"]
    )

    print("-" * 50)
