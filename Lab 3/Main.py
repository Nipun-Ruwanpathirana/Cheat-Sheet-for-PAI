# main.py
import job_utils

# Dataset
jobs = [
    {"title": "Machine Learning Engineer", "company": "TechNova", "salary": 280000, "year": 2023, "skills": ["Python", "TensorFlow", "ML"]},
    {"title": "Data Scientist", "company": "DataWave", "salary": 250000, "year": 2022, "skills": ["Python", "Statistics", "ML"]},
    {"title": "AI Research Engineer", "company": "DeepMind Labs", "salary": 320000, "year": 2023, "skills": ["Deep Learning", "PyTorch", "Research"]},
    {"title": "NLP Engineer", "company": "Lingua Tech", "salary": 260000, "year": 2021, "skills": ["NLP", "Transformers", "Python"]},
    {"title": "Computer Vision Engineer", "company": "VisionAI", "salary": 290000, "year": 2022, "skills": ["OpenCV", "CNN", "Deep Learning"]},
    {"title": "AI Engineer - Healthcare", "company": "MediAI", "salary": 270000, "year": 2021, "skills": ["AI", "Healthcare", "ML"]},
    {"title": "Robotics Engineer", "company": "AutoBots", "salary": 300000, "year": 2023, "skills": ["Robotics", "RL", "Control"]},
    {"title": "AI Ethics Analyst", "company": "EthicSoft", "salary": 220000, "year": 2020, "skills": ["Ethics", "AI", "Governance"]},
    {"title": "Edge AI Engineer", "company": "EdgeWorks", "salary": 265000, "year": 2022, "skills": ["Edge AI", "IoT", "Python"]},
    {"title": "Generative AI Engineer", "company": "CreativeAI", "salary": 330000, "year": 2023, "skills": ["GANs", "LLMs", "Deep Learning"]}
]

print("=== STARTING SMART JOB RECOMMENDATION SYSTEM ===\n")

# ==========================================
# PART 1 & 2: TASKS 1 - 5
# ==========================================

# --- Task 1: Display Jobs ---
print("--- Task 1: Display Jobs ---")
job_utils.display_jobs(jobs)

# --- Task 2: Highest Paying Job ---
print("\n--- Task 2: Highest Paying Job ---")
highest = job_utils.get_highest_paying_job(jobs)
print(f"Highest Paying: {highest['title']} at {highest['company']} (${highest['salary']})")

# --- Task 3: Average Salary & Filtering ---
print("\n--- Task 3: Salary Analysis & Filtering ---")
avg_salary = job_utils.get_average_salary(jobs)
print(f"Average Salary: ${avg_salary:,.2f}")

# Filter Test 1: High salary only
high_paying_jobs = job_utils.filter_jobs(jobs, 300000)
print(f"\nJobs with salary >= 300k: {len(high_paying_jobs)}")
for job in high_paying_jobs:
    print(f"- {job['title']} (${job['salary']})")

# Filter Test 2: Salary + Skill
python_jobs = job_utils.filter_jobs(jobs, 250000, skill="Python")
print(f"\nJobs with salary >= 250k AND Skill 'Python': {len(python_jobs)}")
for job in python_jobs:
    print(f"- {job['title']} at {job['company']}")

# --- Task 4: Skill Statistics ---
print("\n--- Task 4: Skill Statistics (Top 3) ---")
skill_stats = job_utils.get_skill_statistics(jobs)
sorted_skills = sorted(skill_stats.items(), key=lambda item: item[1], reverse=True)
for skill, count in sorted_skills[:3]:
    print(f"{skill}: {count}")

# --- Task 5: Salary Trend ---
print("\n--- Task 5: Salary Trend (Total Salary per Year) ---")
salary_trend = job_utils.get_salary_trend(jobs)
for year, total in sorted(salary_trend.items()):
    print(f"Year {year}: ${total:,.2f}")

# ==========================================
# PART 3: TASKS 6 - 8
# ==========================================

print("\n\n=== PART 3: Advanced Analysis & Queries ===")

# --- Task 6: Job Recommendations ---
print("\n--- Task 6: Recommending Jobs (Skill: Deep Learning) ---")
recommended = job_utils.recommend_jobs(jobs, skill="Deep Learning", top_n=2)
for job in recommended:
    print(f"Recommended: {job['title']} - ${job['salary']}")

# --- Task 7: Job Comparison ---
print("\n--- Task 7: Comparing Two Jobs ---")
job_a = jobs[0]  # ML Engineer (280k)
job_b = jobs[9]  # Gen AI Engineer (330k)
job_utils.compare_jobs(job_a, job_b)

# --- Task 8: Central Query System ---
print("\n--- Task 8: Using 'run_query' System ---")
job_utils.run_query(jobs, "highest_salary")
job_utils.run_query(jobs, "filter", min_salary=270000, skill="Python")
job_utils.run_query(jobs, "recommend", skill="AI", top_n=2)


# ==========================================
# PART 4: TASKS 9 - 14
# ==========================================

print("\n\n=== PART 4: Lambdas, Nested Functions & Monitoring ===")

# --- Task 9: Lambda Expressions ---
print("\n--- Task 9: Direct Lambda Usage ---")

# 9a: Identify highest paying job using lambda
max_lambda = max(jobs, key=lambda x: x['salary'])
print(f"9a. Highest Salary (Lambda): {max_lambda['title']} (${max_lambda['salary']})")

# 9b: Filter jobs posted after 2021 using lambda
recent_jobs = list(filter(lambda x: x['year'] > 2021, jobs))
print(f"9b. Jobs post-2021 (Lambda): Found {len(recent_jobs)}")

# 9c: Sort jobs by salary descending using lambda
sorted_jobs_lambda = sorted(jobs, key=lambda x: x['salary'], reverse=True)
print(f"9c. Top 3 Salaries (Lambda Sort):")
for j in sorted_jobs_lambda[:3]:
    print(f"   - {j['title']}: ${j['salary']}")

# --- Task 10: Nested Function Analysis ---
print("\n--- Task 10: Nested Function Analysis ---")
skill_to_check = "Python"
count_python = job_utils.analyze_skill(jobs, skill_to_check)
print(f"Jobs requiring '{skill_to_check}': {count_python}")

# --- Task 11: Top Skills (Lambda in function) ---
print("\n--- Task 11: Top Skills (via Lambda) ---")
top_skills = job_utils.get_top_skills(jobs, n=3)
print("Top 3 Skills:", top_skills)

# --- Task 14: System Monitoring ---
print("\n--- Task 14: System Monitoring ---")
# This should show a count reflecting all function calls made above
job_utils.get_total_queries()