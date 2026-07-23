import re
from typing import List, Set


class SkillExtractor:

    # =====================================================
    # Master Skill Dictionary
    # =====================================================

    SKILLS: Set[str] = {

        # -------------------------
        # Programming Languages
        # -------------------------

        "python",
        "java",
        "c",
        "c++",
        "c#",
        "javascript",
        "typescript",
        "go",
        "rust",
        "php",
        "ruby",
        "swift",
        "kotlin",
        "scala",
        "r",
        "matlab",

        # -------------------------
        # Frontend
        # -------------------------

        "html",
        "css",
        "bootstrap",
        "tailwind css",
        "react",
        "next.js",
        "vue",
        "angular",
        "jquery",

        # -------------------------
        # Backend
        # -------------------------

        "node.js",
        "express",
        "django",
        "flask",
        "fastapi",
        "spring",
        "spring boot",
        ".net",
        "asp.net",

        # -------------------------
        # Databases
        # -------------------------

        "sql",
        "mysql",
        "postgresql",
        "sqlite",
        "mongodb",
        "oracle",
        "redis",
        "firebase",

        # -------------------------
        # Data Science
        # -------------------------

        "numpy",
        "pandas",
        "matplotlib",
        "seaborn",
        "plotly",
        "scikit-learn",
        "scipy",
        "statsmodels",
        "xgboost",
        "lightgbm",
        "catboost",

        # -------------------------
        # AI / ML
        # -------------------------

        "machine learning",
        "deep learning",
        "artificial intelligence",
        "computer vision",
        "nlp",
        "generative ai",
        "llm",
        "transformers",
        "tensorflow",
        "keras",
        "pytorch",
        "opencv",
        "hugging face",
        "langchain",
        "rag",

        # -------------------------
        # Cloud
        # -------------------------

        "aws",
        "azure",
        "gcp",

        # -------------------------
        # DevOps
        # -------------------------

        "docker",
        "kubernetes",
        "git",
        "github",
        "gitlab",
        "linux",
        "jenkins",
        "terraform",

        # -------------------------
        # APIs
        # -------------------------

        "rest api",
        "graphql",

        # -------------------------
        # BI
        # -------------------------

        "excel",
        "power bi",
        "tableau",

        # -------------------------
        # Soft Skills
        # -------------------------

        "communication",
        "leadership",
        "teamwork",
        "problem solving",
        "critical thinking",
        "time management",

    }

    # =====================================================
    # Skill Aliases
    # =====================================================

    ALIASES = {

        "js": "javascript",
        "ts": "typescript",
        "nodejs": "node.js",
        "postgres": "postgresql",
        "postgresql database": "postgresql",
        "ml": "machine learning",
        "ai": "artificial intelligence",
        "cv": "computer vision",
        "nlp engineer": "nlp",
        "tf": "tensorflow",
        "sklearn": "scikit-learn",
        "hf": "hugging face",

    }

    # =====================================================
    # Clean Text
    # =====================================================

    @staticmethod
    def normalize(text: str) -> str:

        text = text.lower()

        text = re.sub(r"[^\w\s\+\#\.\-]", " ", text)

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    # =====================================================
    # Extract Skills
    # =====================================================

    @classmethod
    def extract(cls, text: str) -> List[str]:

        if not text:
            return []

        text = cls.normalize(text)

        found = set()

        # -------------------------
        # Exact Skill Matching
        # -------------------------

        for skill in cls.SKILLS:

            pattern = r"\b" + re.escape(skill) + r"\b"

            if re.search(pattern, text):

                found.add(skill)

        # -------------------------
        # Alias Matching
        # -------------------------

        for alias, original in cls.ALIASES.items():

            pattern = r"\b" + re.escape(alias) + r"\b"

            if re.search(pattern, text):

                found.add(original)

        return sorted(found)