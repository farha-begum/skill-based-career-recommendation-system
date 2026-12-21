
# 🎯 Skill-Based Career Recommendation System

## 📌 About the Project

The Skill-Based Career Recommendation System is a Python-based web application that helps users discover suitable career opportunities based on their skills, hobbies, interests, educational qualifications and experience.

The system analyzes user profiles and recommends relevant career paths with matching percentages and missing skill information.

## 🚀 Features

- User profile creation
- Technical skill selection
- Soft skill selection
- Hobby selection
- Personal interest selection
- Educational qualification selection
- Career recommendations
- Career matching percentages
- Matched skills analysis
- Missing skills identification
- Interactive Streamlit interface

## 🛠️ Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Matplotlib

## 📂 Project Structure

```text
SBCRS/
│
├── data/
│   ├── jobs.csv
│   ├── skills.csv
│   ├── hobbies.csv
│   ├── interests.csv
│   └── career_skills.csv
│
├── modules/
│   ├── __init__.py
│   └── career_matching.py
│
├── app.py
├── test_dataset.py
├── test_matching.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/skill-based-career-recommendation.git
```

### 2. Open the project directory

```bash
cd skill-based-career-recommendation
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```
https://skill-based-career-recommendation-system-swmfzijswuxjr8sha3wur.streamlit.app/

## 🧠 Recommendation System

The initial recommendation engine compares user skills with the skills associated with different career roles.

It calculates a matching percentage and identifies missing skills that users may need to develop.

## 🔮 Future Enhancements

- Advanced machine learning recommendation algorithms
- Expanded career database
- Hobby and interest-based recommendations
- Education and experience-based filtering
- Career learning roadmaps
- Salary and career growth information
- Personalized course recommendations
- Downloadable career reports

## 👨‍💻 Author

Developed as a Python-based career guidance project.

## 📄 License

This project is intended for educational and research purposes.
