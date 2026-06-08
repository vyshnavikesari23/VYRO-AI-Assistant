import pdfplumber

def analyze_resume(path):

    text = ""

    try:

        with pdfplumber.open(path) as pdf:

            for page in pdf.pages:

                extracted = page.extract_text()

                if extracted:
                    text += extracted

        skills = [
            "python",
            "sql",
            "power bi",
            "tableau",
            "excel",
            "machine learning"
        ]

        found_skills = []

        for skill in skills:

            if skill.lower() in text.lower():

                found_skills.append(skill)

        return f"Skills found: {', '.join(found_skills)}"

    except Exception as e:

        return f"Error analyzing resume: {e}"