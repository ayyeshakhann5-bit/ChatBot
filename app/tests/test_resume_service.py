from app.services.resume_service import extract_skills,match_skills

def test_postgresql_does_not_count_as_sql():
  assert extract_skills("Python and PostgreSQL")==["Python","PostgreSQL"]
  
def test_matched_and_missing_skills():
  result=match_skills(
    "Python,Docker and PostgreSQL",
     "Python,SQL,Docker"
  )  
  
  assert result["matched_skills"]==["Python","Docker"]
  assert result["missing_skills"]==["SQL"]
  assert result["match_percentage"]==66.67
  
def test_no_recognized_required_skills():
  result=match_skills("Python","Strong Communication skills")
  assert result["required_skills"]==[]
  assert result["match_percentage"] is None  
  