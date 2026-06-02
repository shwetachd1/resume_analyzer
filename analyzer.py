# Read resume file
with open("resume.txt", "r") as file:
    resume_text = file.read()

# Read job description file
with open("job_description.txt", "r") as file:
    job_text = file.read()

# Print to verify
print("Resume Content:\n", resume_text)
print("\nJob Description:\n", job_text)

import json
with open("skills.json", "r") as file:
    skills_data = json.load(file)


# Combine all skills into one list
all_skills = skills_data["technical_skills"] + skills_data["soft_skills"]

import string

def clean_text(text):
    text = text.lower()
    for char in string.punctuation:
        text = text.replace(char, "")
    return text

# Clean texts
clean_resume = clean_text(resume_text)
clean_job = clean_text(job_text)

#extract skills from text
def extract_skills(text, skills_list):
    found_skills = set()

    for skill in skills_list:
        if skill in text:
            found_skills.add(skill)

    return found_skills

#apply to resume and job
resume_skills = extract_skills(clean_resume, all_skills)
job_skills = extract_skills(clean_job, all_skills)

print("\nResume Skills:", resume_skills)
print("Job Skills:", job_skills)

# STEP 6: Matching skills
matched_skills = resume_skills.intersection(job_skills)
missing_skills = job_skills.difference(resume_skills)

print("\nMatched Skills:", matched_skills)
print("Missing Skills:", missing_skills)

# STEP 7: Calculate match score

def calculate_score(matched, total):
    if total == 0:
        return 0
    score = (len(matched) / total) * 100
    return round(score, 2)

match_score = calculate_score(matched_skills, len(job_skills))

print("\nMatch Score:", match_score, "%")


# STEP 8: Generate recommendation

def generate_recommendation(score):
    if score >= 75:
        return "Strong match – candidate is well aligned with the job requirements."
    elif score >= 50:
        return "Moderate match – consider improving missing skills."
    else:
        return "Low match – significant skill gaps found."

recommendation = generate_recommendation(match_score)

print("\nRecommendation:", recommendation)