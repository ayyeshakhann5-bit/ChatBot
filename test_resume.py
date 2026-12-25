from app.services.resume_service import extract_resume_text,extract_skills

# text=extract_resume_text("test_resumes/Ayesha_khan (7).pdf")
# # print(text)

# print("Skills:",extract_skills(text))

print(extract_skills("Python and PostgreSQL"))
print(extract_skills("SQL, Python and Docker"))