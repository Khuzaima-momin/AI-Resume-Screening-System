import re
from typing import List, Set


class SkillExtractor:
    """
    Professional ATS Skill Extractor

    Features
    --------
    ✓ Exact Skill Matching
    ✓ Alias Matching
    ✓ Phrase Matching
    ✓ Multi-word Skills
    ✓ Duplicate Removal
    ✓ Case Insensitive
    ✓ Symbol Support (C++, C#, .NET)
    ✓ Resume Friendly
    """

    # =====================================================
    # MASTER SKILL DATABASE
    # =====================================================

    SKILLS: Set[str] = {

        # -------------------------------------------------
        # Programming Languages
        # -------------------------------------------------

        "python",
        "java",
        "c",
        "c++",
        "c#",
        "javascript",
        "typescript",
        "go",
        "golang",
        "rust",
        "php",
        "ruby",
        "swift",
        "kotlin",
        "scala",
        "r",
        "matlab",

        # -------------------------------------------------
        # Frontend
        # -------------------------------------------------

        "html",
        "html5",
        "css",
        "css3",
        "bootstrap",
        "tailwind",
        "tailwind css",
        "react",
        "reactjs",
        "next.js",
        "nextjs",
        "vue",
        "vue.js",
        "angular",
        "jquery",

        # -------------------------------------------------
        # Backend
        # -------------------------------------------------

        "node.js",
        "express",
        "express.js",
        "django",
        "flask",
        "fastapi",
        "spring",
        "spring boot",
        ".net",
        "asp.net",
        "laravel",

        # -------------------------------------------------
        # Database
        # -------------------------------------------------

        "sql",
        "mysql",
        "postgresql",
        "postgres",
        "sqlite",
        "mongodb",
        "oracle",
        "redis",
        "firebase",

        # -------------------------------------------------
        # Data Science
        # -------------------------------------------------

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

        # -------------------------------------------------
        # Artificial Intelligence
        # -------------------------------------------------

        "machine learning",
        "deep learning",
        "artificial intelligence",
        "computer vision",
        "natural language processing",
        "nlp",
        "generative ai",
        "large language models",
        "llm",
        "tensorflow",
        "keras",
        "pytorch",
        "opencv",
        "hugging face",
        "transformers",
        "langchain",
        "langgraph",
        "llamaindex",
        "rag",
        "vector database",
        "embedding",

        # -------------------------------------------------
        # Cloud
        # -------------------------------------------------

        "aws",
        "amazon web services",
        "azure",
        "gcp",
        "google cloud",

        # -------------------------------------------------
        # DevOps
        # -------------------------------------------------

        "docker",
        "kubernetes",
        "git",
        "github",
        "gitlab",
        "linux",
        "jenkins",
        "terraform",
        "ci/cd",

        # -------------------------------------------------
        # APIs
        # -------------------------------------------------

        "rest api",
        "restful api",
        "graphql",

        # -------------------------------------------------
        # BI
        # -------------------------------------------------

        "excel",
        "power bi",
        "tableau",

        # -------------------------------------------------
        # Soft Skills
        # -------------------------------------------------

        "communication",
        "leadership",
        "teamwork",
        "problem solving",
        "critical thinking",
        "time management",
        "presentation",
        "analytical thinking",
    }

    # =====================================================
    # Skill Aliases
    # =====================================================

    ALIASES = {

        "js": "javascript",
        "ts": "typescript",
        "nodejs": "node.js",
        "expressjs": "express",
        "reactjs": "react",
        "nextjs": "next.js",
        "vuejs": "vue",
        "postgres": "postgresql",
        "postgres database": "postgresql",
        "postgresql database": "postgresql",

        "ml": "machine learning",
        "ai": "artificial intelligence",
        "cv": "computer vision",
        "nlp engineer": "nlp",
        "tf": "tensorflow",
        "hf": "hugging face",
        "sklearn": "scikit-learn",
        "google cloud platform": "gcp",
        "amazon web service": "aws",
    }

    # =====================================================
    # Normalize Text
    # =====================================================

    @staticmethod
    def normalize(text: str) -> str:

        text = text.lower()

        text = re.sub(
            r"[^\w\s\+\#\.\-/]",
            " ",
            text,
        )

        text = re.sub(
            r"\s+",
            " ",
            text,
        )

        return text.strip()
        # =====================================================
    # Extract Skills
    # =====================================================

    @classmethod
    def extract(
        cls,
        text: str,
    ) -> List[str]:

        if not text:
            return []

        text = cls.normalize(text)

        found = set()

        # ============================================
        # Exact Skill Matching
        # ============================================

        for skill in cls.SKILLS:

            escaped = re.escape(skill)

            pattern = rf"(?<!\w){escaped}(?!\w)"

            if re.search(pattern, text):

                found.add(skill)

        # ============================================
        # Alias Matching
        # ============================================

        for alias, original in cls.ALIASES.items():

            escaped = re.escape(alias)

            pattern = rf"(?<!\w){escaped}(?!\w)"

            if re.search(pattern, text):

                found.add(original)

        # ============================================
        # AI Phrase Detection
        # ============================================

        phrase_map = {

            "large language model": "llm",

            "large language models": "llm",

            "retrieval augmented generation": "rag",

            "retrieval-augmented generation": "rag",

            "natural language processing": "nlp",

            "computer vision": "computer vision",

            "artificial intelligence": "artificial intelligence",

            "machine learning": "machine learning",

            "deep learning": "deep learning",

            "amazon web services": "aws",

            "google cloud platform": "gcp",

            "google cloud": "gcp",

            "powerbi": "power bi",

            "restful api": "rest api",

            "rest api": "rest api",

            "huggingface": "hugging face",

            "tailwindcss": "tailwind css",

            "springboot": "spring boot",

        }

        for phrase, skill in phrase_map.items():

            if phrase in text:

                found.add(skill)

        # ============================================
        # Programming Language Detection
        # ============================================

        language_patterns = {

            "python": r"\bpython\b",

            "java": r"\bjava\b",

            "c++": r"\bc\+\+\b",

            "c#": r"\bc#\b",

            "javascript": r"\bjavascript\b",

            "typescript": r"\btypescript\b",

            "go": r"\bgo(lang)?\b",

            "php": r"\bphp\b",

            "ruby": r"\bruby\b",

            "swift": r"\bswift\b",

            "kotlin": r"\bkotlin\b",

        }

        for language, pattern in language_patterns.items():

            if re.search(pattern, text):

                found.add(language)

        # ============================================
        # Framework Detection
        # ============================================

        framework_patterns = {

            "react": r"\breact\b",

            "next.js": r"\bnext\.?js\b",

            "vue": r"\bvue\b",

            "angular": r"\bangular\b",

            "django": r"\bdjango\b",

            "flask": r"\bflask\b",

            "fastapi": r"\bfastapi\b",

            "express": r"\bexpress\b",

            "spring": r"\bspring\b",

            "spring boot": r"\bspring\s+boot\b",

            "laravel": r"\blaravel\b",

            ".net": r"\.net\b",

            "asp.net": r"\basp\.net\b",

        }

        for framework, pattern in framework_patterns.items():

            if re.search(pattern, text):

                found.add(framework)

        # ============================================
        # Database Detection
        # ============================================

        databases = [

            "mysql",

            "postgresql",

            "sqlite",

            "mongodb",

            "redis",

            "firebase",

            "oracle",

        ]

        for db in databases:

            if db in text:

                found.add(db)

        # ============================================
        # Cloud & DevOps Detection
        # ============================================

        cloud_tools = [

            "aws",

            "azure",

            "gcp",

            "docker",

            "kubernetes",

            "terraform",

            "jenkins",

            "linux",

            "git",

            "github",

            "gitlab",

        ]

        for tool in cloud_tools:

            if tool in text:

                found.add(tool)

        # ============================================
        # Data Science & AI Detection
        # ============================================

        ai_tools = [

            "numpy",

            "pandas",

            "matplotlib",

            "seaborn",

            "plotly",

            "scikit-learn",

            "tensorflow",

            "keras",

            "pytorch",

            "opencv",

            "transformers",

            "hugging face",

            "langchain",

            "langgraph",

            "llamaindex",

            "xgboost",

            "lightgbm",

            "catboost",

            "embedding",

            "vector database",

        ]

        for tool in ai_tools:

            if tool in text:

                found.add(tool)

        # ============================================
        # Soft Skills
        # ============================================

        soft_skills = [

            "communication",

            "leadership",

            "teamwork",

            "problem solving",

            "critical thinking",

            "time management",

            "presentation",

            "analytical thinking",

        ]

        for skill in soft_skills:

            if skill in text:

                found.add(skill)                
        # ============================================
        # Resume Keyword Boost
        # ============================================

        keyword_boost = {

            "internship": [
                "intern",
                "internship",
            ],

            "project": [
                "project",
                "projects",
            ],

            "github": [
                "github",
            ],

            "portfolio": [
                "portfolio",
            ],

            "api": [
                "api",
                "apis",
            ],

            "sql": [
                "sql",
            ],

            "oop": [
                "oop",
                "object oriented programming",
            ],

            "data structures": [
                "data structures",
            ],

            "algorithms": [
                "algorithm",
                "algorithms",
            ],

        }

        for skill, keywords in keyword_boost.items():

            for keyword in keywords:

                if keyword in text:

                    found.add(skill)

        # ============================================
        # Remove Invalid Values
        # ============================================

        cleaned = []

        for skill in found:

            skill = skill.strip()

            if len(skill) == 0:

                continue

            cleaned.append(skill)

        # ============================================
        # Professional Job Titles Detection
        # ============================================

        job_titles = {

            "machine learning": [
                "machine learning engineer",
                "ml engineer",
                "machine learning developer",
            ],

            "data science": [
                "data scientist",
                "data science",
            ],

            "artificial intelligence": [
                "ai engineer",
                "artificial intelligence engineer",
                "artificial intelligence developer",
            ],

            "computer vision": [
                "computer vision engineer",
            ],

            "nlp": [
                "nlp engineer",
                "natural language processing engineer",
            ],

            "backend": [
                "backend developer",
                "backend engineer",
            ],

            "frontend": [
                "frontend developer",
                "front end developer",
                "front-end developer",
            ],

            "full stack": [
                "full stack developer",
                "full-stack developer",
                "fullstack developer",
            ],

            "python": [
                "python developer",
            ],

            "software engineering": [
                "software engineer",
                "software developer",
            ],

            "devops": [
                "devops engineer",
            ],

            "cloud": [
                "cloud engineer",
                "cloud developer",
            ],

        }

        for mapped_skill, titles in job_titles.items():

            for title in titles:

                if title in text:

                    found.add(mapped_skill)            

        # ============================================
        # Sort Skills
        # ============================================

        cleaned = sorted(cleaned)

        return cleaned  

                  