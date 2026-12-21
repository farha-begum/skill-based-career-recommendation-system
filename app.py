
import streamlit as st
import pandas as pd

from modules.career_matching import CareerMatcher


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Career Recommendation System",
    page_icon="🎯",
    layout="wide"
)


# --------------------------------
# LOAD DATA
# --------------------------------

@st.cache_resource
def load_matcher():
    return CareerMatcher()


matcher = load_matcher()

skills_df = pd.read_csv("data/skills.csv")
hobbies_df = pd.read_csv("data/hobbies.csv")
interests_df = pd.read_csv("data/interests.csv")


# --------------------------------
# APPLICATION HEADER
# --------------------------------

st.title("🎯 Skill-Based Career Recommendation System")

st.write(
    "Discover career opportunities based on your "
    "skills, hobbies, interests and qualifications."
)

st.divider()


# --------------------------------
# USER PROFILE
# --------------------------------

st.header("👤 Create Your Career Profile")

name = st.text_input("Enter your name")

age = st.number_input(
    "Enter your age",
    min_value=15,
    max_value=80,
    value=21
)

education = st.selectbox(
    "Select your educational qualification",
    [
        "High School",
        "Diploma",
        "Bachelor's Degree",
        "Master's Degree",
        "PhD",
        "Other"
    ]
)

experience = st.selectbox(
    "Work Experience",
    [
        "Fresher",
        "Less than 1 year",
        "1-3 years",
        "3-5 years",
        "More than 5 years"
    ]
)


# --------------------------------
# SKILL SELECTION
# --------------------------------

st.divider()

st.header("💻 Select Your Skills")

technical_skills = skills_df[
    skills_df["skill_category"] != "Soft Skills"
]["skill_name"].tolist()

soft_skills = skills_df[
    skills_df["skill_category"] == "Soft Skills"
]["skill_name"].tolist()

selected_technical = st.multiselect(
    "Select your technical skills",
    technical_skills
)

selected_soft = st.multiselect(
    "Select your soft skills",
    soft_skills
)


# --------------------------------
# HOBBIES
# --------------------------------

st.divider()

st.header("🎨 Your Hobbies")

hobby_options = hobbies_df[
    "hobby_name"
].tolist()

selected_hobbies = st.multiselect(
    "Select your hobbies",
    hobby_options
)


# --------------------------------
# INTERESTS
# --------------------------------

st.divider()

st.header("❤️ Your Interests")

interest_options = interests_df[
    "interest_name"
].tolist()

selected_interests = st.multiselect(
    "Select your interests",
    interest_options
)


# --------------------------------
# CAREER RECOMMENDATION
# --------------------------------

st.divider()

if st.button(
    "🚀 Find My Best Career",
    type="primary",
    use_container_width=True
):

    if not name.strip():

        st.warning("Please enter your name.")

    elif not selected_technical and not selected_soft:

        st.warning("Please select at least one skill.")

    else:

        user_skills = (
            selected_technical +
            selected_soft
        )

        recommendations = matcher.recommend_careers(
            user_skills
        )

        st.success(
            f"Hello {name}! Your career analysis is ready."
        )

        st.header("🏆 Your Top Career Recommendations")

        for index, career in enumerate(
            recommendations,
            start=1
        ):

            with st.expander(
                f"{index}. {career['Career']} - "
                f"{career['Match Percentage']}% Match",
                expanded=(index == 1)
            ):

                st.progress(
                    career["Match Percentage"] / 100
                )

                st.subheader("Matching Skills")

                if career["Matched Skills"]:

                    st.write(
                        ", ".join(
                            career["Matched Skills"]
                        )
                    )

                else:

                    st.write("No matching skills found.")

                st.subheader("Skills You Need to Develop")

                if career["Missing Skills"]:

                    st.write(
                        ", ".join(
                            career["Missing Skills"]
                        )
                    )

                else:

                    st.write(
                        "You have all the listed skills!"
                    )

                st.subheader("Career Information")

                job_info = matcher.jobs[
                    matcher.jobs["job_title"]
                    == career["Career"]
                ]

                if not job_info.empty:

                    st.write(
                        "**Career Category:**",
                        job_info.iloc[0]["category"]
                    )

                    st.write(
                        "**Education:**",
                        job_info.iloc[0]["education"]
                    )

                    st.write(
                        "**Work Environment:**",
                        job_info.iloc[0]["work_environment"]
                    )

        st.balloons()


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "Skill-Based Career Recommendation System | "
    "Developed using Python and Streamlit"
)
