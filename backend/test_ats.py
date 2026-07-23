from app.utils.skill_extractor import SkillExtractor

text = """
Python
FastAPI
Machine Learning
TensorFlow
Git
Docker
PostgreSQL
"""

skills = SkillExtractor.extract(text)

print(skills)