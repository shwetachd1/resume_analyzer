import os
import json
import re

"""setting up the file folder path with os module"""

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

resumes_folder = os.path.join(BASE_DIR, "resumes")
job_desc_folder = os.path.join(BASE_DIR, "job_descriptions")
skills_path = os.path.join(BASE_DIR, "skills.json")

"""bring resumes and job descriptions from folder"""

def load_files_from_folder(folder_path):
    files_data = {}

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            with open(os.path.join(folder_path, filename), "r") as file:
                files_data[filename] = file.read()

    return files_data

resumes = load_files_from_folder(resumes_folder)
job_descriptions = load_files_from_folder(job_desc_folder)

"""read skills json"""

with open(skills_path, "r") as file:
    skills_data = json.load(file)

all_skills = skills_data["technical_skills"] + skills_data["soft_skills"]

""" cleaning text here"""

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

"""extract skills from json"""

def extract_skills(text, skills_list):
    found_skills = set()
    text = clean_text(text)

    for skill in skills_list:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        if re.search(pattern, text):
            found_skills.add(skill)

    return found_skills

"""calculate the match score"""

def calculate_score(matched, total):
    if total == 0:
        return 0
    return round((len(matched) / total) * 100, 2)

"""create recommendation for best matched job using the scores"""

def generate_recommendation(score):
    if score >= 75:
        return "Strong match – candidate is well aligned with the job requirements."
    elif score >= 50:
        return "Moderate match – consider improving missing skills."
    else:
        return "Low match – significant skill gaps found."

"""calculate skills count"""

def get_skill_frequency(text, skills_list):
    text = clean_text(text)
    freq = {}

    for skill in skills_list:
        pattern = r"\b" + re.escape(skill.lower()) + r"\b"
        matches = re.findall(pattern, text)

        if matches:
            freq[skill] = len(matches)

    return freq

"""create top missing skills"""

def get_top_missing_skills(missing_skills, skill_freq):
    ranked = []

    for skill in missing_skills:
        importance = skill_freq.get(skill, 0)
        ranked.append((skill, importance))

    ranked.sort(key=lambda x: x[1], reverse=True)

    return [skill for skill, _ in ranked]

"""generate advice"""

def generate_career_advice(best_jd_name, best_result):

    matched = list(best_result["matched"])
    missing = best_result["top_missing"]

    role = best_jd_name.replace(".txt", "").replace("_", " ").title()

    advice = f"\n Career Direction: {role}\n"

    if matched:
        advice += f"\n Your Strengths: {', '.join(matched[:3])}"

    if missing:
        advice += f"\n Focus on Learning: {', '.join(missing[:3])}"

    if best_result["score"] >= 75:
        advice += "\n\n You are job-ready for this role. Start applying confidently."
    elif best_result["score"] >= 50:
        advice += "\n\n You’re close! Improving the missing skills can boost your chances."
    else:
        advice += "\n\n You need to build core skills before targeting this role."

    return advice

"""create report file"""

def generate_report(results, best_jd_name, best_score, career_advice, resume_name):

    report = []
    report.append("RESUME ANALYSIS REPORT\n\n")
    report.append(f" Resume Analyzed: {resume_name}\n")
    report.append("=" * 50 + "\n\n")
    report.append("BEST JOB RECOMMENDATION\n")
    report.append(f"{best_jd_name} ({best_score}% match)\n")
    report.append("-" * 50 + "\n\n")

    report.append("CAREER ADVICE\n")
    report.append(career_advice + "\n")
    report.append("-" * 50 + "\n\n")

    report.append("DETAILED MATCH RESULTS\n\n")

    for jd_name, result in results:
        report.append(f" {jd_name}\n")
        report.append(f"Match Score: {result['score']}%\n")
        report.append(f"Matched Skills: {list(result['matched'])}\n")
        report.append(f"Missing Skills: {list(result['missing'])}\n")
        report.append(f"Top Skills to Learn: {result['top_missing'][:3]}\n")
        report.append(f"Recommendation: {result['recommendation']}\n")
        report.append("-" * 50 + "\n")

    return "".join(report)

"""classes for better handling"""

class Resume:
    def __init__(self, text, skills_list):
        self.text = text
        self.skills = extract_skills(text, skills_list)

class JobDescription:
    def __init__(self, text, skills_list):
        self.text = text
        self.skills = extract_skills(text, skills_list)

class ResumeAnalyzer:
    def __init__(self, resume, job_description):
        self.resume = resume
        self.job = job_description

    def analyze(self):
        matched = self.resume.skills.intersection(self.job.skills)
        missing = self.job.skills.difference(self.resume.skills)

        score = calculate_score(matched, len(self.job.skills))
        recommendation = generate_recommendation(score)

        skill_freq = get_skill_frequency(self.job.text, all_skills)
        top_missing = get_top_missing_skills(missing, skill_freq)

        return {
            "score": score,
            "matched": matched,
            "missing": missing,
            "top_missing": top_missing,
            "recommendation": recommendation
        }

"""user input - display all resumes, and have the user select the resume they want to analyze"""

print("\nAvailable Resumes:")
for i, name in enumerate(resumes.keys(), start=1):
    print(f"{i}. {name}")

resume_choice = int(input("Select resume number: ")) - 1
selected_resume_name = list(resumes.keys())[resume_choice]
selected_resume_text = resumes[selected_resume_name]

print(f"\nYou selected: {selected_resume_name}")

"""analyze it with all available .txt JDs"""

results = []

resume_obj = Resume(selected_resume_text, all_skills)

for jd_name, jd_text in job_descriptions.items():
    jd_obj = JobDescription(jd_text, all_skills)

    analyzer = ResumeAnalyzer(resume_obj, jd_obj)
    result = analyzer.analyze()

    results.append((jd_name, result))

"""sort results"""

results.sort(key=lambda x: x[1]["score"], reverse=True)

"""display best match and recommendation"""

best_job = results[0]
best_jd_name = best_job[0]
best_score = best_job[1]["score"]

print("\n BEST JOB RECOMMENDATION:")
print(f" {best_jd_name} ({best_score}% match)")
print("=" * 50)

career_advice = generate_career_advice(best_jd_name, best_job[1])
print(career_advice)
print("=" * 50)

"""display all results, match score analysis for for every JD"""

print("\n Match Results:\n")

for jd_name, result in results:
    print(f" {jd_name}")
    print(f"Match Score: {result['score']}%")
    print(f"Matched Skills: {list(result['matched'])}")
    print(f"Missing Skills: {list(result['missing'])}")
    print(f"Top Skills to Learn: {result['top_missing'][:3]}")
    print(f"Recommendation: {result['recommendation']}")
    print("-" * 50)

"""save and export report"""

report_text = generate_report(
    results,
    best_jd_name,
    best_score,
    career_advice,
    selected_resume_name
)

report_filename = f"report_{selected_resume_name.replace('.txt','')}.txt"
report_path = os.path.join(BASE_DIR, report_filename)

with open(report_path, "w") as file:
    file.write(report_text)

print(f"\n Report saved to: {report_path}")