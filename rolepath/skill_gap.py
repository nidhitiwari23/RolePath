"""Compare your skills with the skills a job asks for."""

my_skills = {"python", "sql", "excel"}
job_skills = {"python", "sql", "machine learning", "docker"}

matched = my_skills & job_skills
missing = job_skills - my_skills
score = len(matched) / len(job_skills) * 100

print("Skills you have:", sorted(matched))
print("Skills to learn:", sorted(missing))
print(f"You cover {score:.0f}% of this job's skills")
