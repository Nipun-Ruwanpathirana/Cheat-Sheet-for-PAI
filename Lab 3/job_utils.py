# job_utils.py

# --- Task 12: Global Variable ---
total_queries = 0

def _increment_queries():
    """
    Task 13: Helper function to increment the global query counter.
    This is called inside every major function.
    """
    global total_queries
    total_queries += 1

def get_total_queries():
    """
    Task 14: Returns and prints the total number of function invocations.
    """
    print(f"\n[System Log] Total function invocations: {total_queries}")
    return total_queries

# --- Existing Functions (Updated with tracking) ---

def display_jobs(jobs, year=None):
    _increment_queries() # Tracking
    print(f"\n--- Job List (Year: {year if year else 'All'}) ---")
    found = False
    for job in jobs:
        if year is None or job['year'] == year:
            print(f"- {job['title']} at {job['company']}")
            found = True
    if not found:
        print(f"No jobs found for the year {year}.")

def get_highest_paying_job(jobs):
    _increment_queries() # Tracking
    if not jobs: return None
    highest_job = jobs[0]
    for job in jobs:
        if job['salary'] > highest_job['salary']:
            highest_job = job
    return highest_job

def get_average_salary(jobs):
    _increment_queries() # Tracking
    if not jobs: return 0
    return sum(job['salary'] for job in jobs) / len(jobs)

def filter_jobs(jobs, min_salary, skill=None):
    _increment_queries() # Tracking
    filtered_jobs = []
    for job in jobs:
        if job['salary'] >= min_salary:
            if skill:
                if skill in job['skills']:
                    filtered_jobs.append(job)
            else:
                filtered_jobs.append(job)
    return filtered_jobs

def get_skill_statistics(jobs):
    _increment_queries() # Tracking
    skill_counts = {}
    for job in jobs:
        for skill in job['skills']:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
    return skill_counts

def get_salary_trend(jobs):
    _increment_queries() # Tracking
    salary_trend = {}
    for job in jobs:
        year = job['year']
        salary = job['salary']
        salary_trend[year] = salary_trend.get(year, 0) + salary
    return salary_trend

def recommend_jobs(jobs, skill, top_n=2):
    _increment_queries() # Tracking
    matching_jobs = [job for job in jobs if skill in job['skills']]
    # Task 6b: Use sorting logic inside function
    matching_jobs.sort(key=lambda x: x['salary'], reverse=True)
    return matching_jobs[:top_n]

def compare_jobs(job1, job2):
    _increment_queries() # Tracking
    print(f"\nComparing '{job1['title']}' vs '{job2['title']}':")
    if job1['salary'] > job2['salary']:
        diff = job1['salary'] - job2['salary']
        print(f"-> {job1['title']} pays ${diff:,.2f} more.")
    elif job2['salary'] > job1['salary']:
        diff = job2['salary'] - job1['salary']
        print(f"-> {job2['title']} pays ${diff:,.2f} more.")
    else:
        print("-> Both jobs have the same salary.")

def run_query(jobs, query_type, **kwargs):
    _increment_queries() # Tracking
    print(f"\n[Query System] Executing query: {query_type}...")
    
    if query_type == 'highest_salary':
        result = get_highest_paying_job(jobs)
        print(f"Result: {result['title']} (${result['salary']})")
        return result
    elif query_type == 'filter':
        return filter_jobs(jobs, kwargs.get('min_salary', 0), kwargs.get('skill'))
    elif query_type == 'recommend':
        return recommend_jobs(jobs, kwargs.get('skill'), kwargs.get('top_n', 2))
    elif query_type == 'salary_trend':
        return get_salary_trend(jobs)
    else:
        print("Unknown query type.")
        return None

# --- New Functions for Final Part ---

def analyze_skill(jobs, skill):
    """
    Task 10: Checks whether a job contains the specified skill using a nested function.
    Returns the total count of matching jobs.
    """
    _increment_queries() # Tracking
    
    # Nested function definition
    def check_skill_in_job(job_skills):
        return skill in job_skills

    count = 0
    for job in jobs:
        # Calling the nested function
        if check_skill_in_job(job['skills']):
            count += 1
    return count

def get_top_skills(jobs, n=5):
    """
    Task 11: Return top N skills using sorted() with a lambda function.
    """
    _increment_queries() # Tracking
    
    # 1. Build frequency dictionary (reusing logic or calling helper)
    skill_counts = {}
    for job in jobs:
        for skill in job['skills']:
            skill_counts[skill] = skill_counts.get(skill, 0) + 1
            
    # 2. Use sorted() with lambda
    # .items() gives list of tuples: [('Python', 5), ('ML', 4)...]
    # lambda x: x[1] sorts by the count (the second item in tuple)
    sorted_skills = sorted(skill_counts.items(), key=lambda x: x[1], reverse=True)
    
    return sorted_skills[:n]