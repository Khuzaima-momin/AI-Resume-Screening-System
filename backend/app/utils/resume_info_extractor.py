import re
from typing import Dict, List, Optional


class ResumeInfoExtractor:
    """
    Professional Resume Information Extractor

    Extracts:
    - Candidate Name
    - Email
    - Phone
    - LinkedIn
    - GitHub
    - Portfolio
    - Location
    - Skills
    - Education
    - Degree
    - University
    - Experience
    - Experience Years
    - Certifications
    - Projects
    - Languages
    """

    # =====================================================
    # Regular Expressions
    # =====================================================

    EMAIL_PATTERN = re.compile(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    )

    PHONE_PATTERN = re.compile(
        r"(\+?\d[\d\s\-\(\)]{8,18}\d)"
    )

    LINKEDIN_PATTERN = re.compile(
        r"(https?:\/\/)?(www\.)?linkedin\.com\/[A-Za-z0-9_\-\/]+",
        re.IGNORECASE,
    )

    GITHUB_PATTERN = re.compile(
        r"(https?:\/\/)?(www\.)?github\.com\/[A-Za-z0-9_\-]+",
        re.IGNORECASE,
    )

    PORTFOLIO_PATTERN = re.compile(
        r"(https?:\/\/)?(www\.)?[A-Za-z0-9\-]+\.(com|dev|me|io|net|site|tech)",
        re.IGNORECASE,
    )

    # =====================================================
    # Common Degrees
    # =====================================================

    DEGREES = [

        "bachelor",

        "master",

        "phd",

        "bs",

        "b.sc",

        "bsc",

        "be",

        "b.e",

        "btech",

        "mtech",

        "mba",

        "ms",

        "msc",

        "m.sc",

        "associate",

        "doctor",

        "computer science",

        "software engineering",

        "artificial intelligence",

        "information technology",

        "data science",

        "cyber security",

    ]

    # =====================================================
    # Education Keywords
    # =====================================================

    EDUCATION_KEYWORDS = [

        "university",

        "college",

        "institute",

        "school",

        "faculty",

        "academy",

    ]

    # =====================================================
    # Experience Keywords
    # =====================================================

    EXPERIENCE_KEYWORDS = [

        "experience",

        "employment",

        "internship",

        "intern",

        "worked",

        "developer",

        "engineer",

        "research",

        "freelance",

    ]

    # =====================================================
    # Certification Keywords
    # =====================================================

    CERTIFICATION_KEYWORDS = [

        "certificate",

        "certification",

        "certified",

        "coursera",

        "udemy",

        "google",

        "aws",

        "microsoft",

        "ibm",

        "meta",

        "oracle",

        "cisco",

    ]

    # =====================================================
    # Project Keywords
    # =====================================================

    PROJECT_KEYWORDS = [

        "project",

        "projects",

        "developed",

        "built",

        "implemented",

        "created",

        "designed",

    ]

    # =====================================================
    # Language Keywords
    # =====================================================

    LANGUAGE_KEYWORDS = [

        "english",

        "urdu",

        "arabic",

        "hindi",

        "french",

        "german",

        "chinese",

        "spanish",

    ]

    # =====================================================
    # Clean Text
    # =====================================================

    @staticmethod
    def clean_text(text: str) -> str:

        if not text:
            return ""

        text = text.replace("\r", "\n")

        text = re.sub(r"\n+", "\n", text)

        text = re.sub(r"[ \t]+", " ", text)

        return text.strip()

    # =====================================================
    # Resume Lines
    # =====================================================

    @staticmethod
    def get_lines(text: str) -> List[str]:

        return [

            line.strip()

            for line in text.split("\n")

            if line.strip()

        ]

    # =====================================================
    # Candidate Name
    # =====================================================

    @classmethod
    def extract_name(
        cls,
        lines: List[str],
    ) -> str:

        if not lines:
            return "Unknown Candidate"

        for line in lines[:5]:

            words = line.split()

            if (
                2 <= len(words) <= 4
                and
                len(line) < 40
                and
                "@" not in line
                and
                "http" not in line.lower()
                and
                not any(char.isdigit() for char in line)
            ):

                return line.title()

        return "Unknown Candidate"

    # =====================================================
    # Email
    # =====================================================

    @classmethod
    def extract_email(
        cls,
        text: str,
    ) -> Optional[str]:

        match = cls.EMAIL_PATTERN.search(text)

        return match.group(0) if match else None

    # =====================================================
    # Phone
    # =====================================================

    @classmethod
    def extract_phone(
        cls,
        text: str,
    ) -> Optional[str]:

        match = cls.PHONE_PATTERN.search(text)

        if not match:
            return None

        phone = match.group(0)

        phone = re.sub(r"\s+", " ", phone)

        return phone.strip()

    # =====================================================
    # LinkedIn
    # =====================================================

    @classmethod
    def extract_linkedin(
        cls,
        text: str,
    ) -> Optional[str]:

        match = cls.LINKEDIN_PATTERN.search(text)

        if match:
            return match.group(0)

        return None

    # =====================================================
    # GitHub
    # =====================================================

    @classmethod
    def extract_github(
        cls,
        text: str,
    ) -> Optional[str]:

        match = cls.GITHUB_PATTERN.search(text)

        if match:
            return match.group(0)

        return None

    # =====================================================
    # Portfolio Website
    # =====================================================

    @classmethod
    def extract_portfolio(
        cls,
        text: str,
    ) -> Optional[str]:

        websites = cls.PORTFOLIO_PATTERN.findall(text)

        if not websites:
            return None

        ignored = {

            "linkedin.com",

            "github.com",

            "gmail.com",

            "hotmail.com",

            "yahoo.com",

            "outlook.com",

        }

        for match in cls.PORTFOLIO_PATTERN.finditer(text):

            url = match.group(0)

            lower = url.lower()

            if not any(domain in lower for domain in ignored):

                return url

        return None

    # =====================================================
    # Location
    # =====================================================

    @classmethod
    def extract_location(
        cls,
        lines: List[str],
    ) -> Optional[str]:

        location_keywords = [

            "pakistan",
            "india",
            "usa",
            "uk",
            "canada",
            "australia",
            "lahore",
            "karachi",
            "islamabad",
            "faisalabad",
            "multan",
            "peshawar",
            "rawalpindi",
            "sialkot",

        ]

        for line in lines[:15]:

            lower = line.lower()

            for keyword in location_keywords:

                if keyword in lower:

                    return line

        return None

    # =====================================================
    # Degree
    # =====================================================

    @classmethod
    def extract_degree(
        cls,
        text: str,
    ) -> Optional[str]:

        lower = text.lower()

        for degree in cls.DEGREES:

            if degree in lower:

                return degree.title()

        return None

    # =====================================================
    # University
    # =====================================================

    @classmethod
    def extract_university(
        cls,
        lines: List[str],
    ) -> Optional[str]:

        for line in lines:

            lower = line.lower()

            if any(

                keyword in lower

                for keyword in cls.EDUCATION_KEYWORDS

            ):

                return line

        return None

    # =====================================================
    # Experience Section
    # =====================================================

    @classmethod
    def extract_experience_section(
        cls,
        lines: List[str],
    ) -> List[str]:

        experience = []

        capture = False

        stop_headers = {

            "education",

            "projects",

            "skills",

            "certifications",

            "languages",

            "references",

        }

        for line in lines:

            lower = line.lower()

            if any(

                keyword in lower

                for keyword in cls.EXPERIENCE_KEYWORDS

            ):

                capture = True

            if capture:

                if lower in stop_headers:

                    break

                experience.append(line)

        return experience

    # =====================================================
    # =====================================================
    # Years of Experience
    # =====================================================

    @classmethod
    def extract_experience_years(
        cls,
        text: str,
    ) -> float:

        text = text.lower()

        patterns = [

            r"(\d+(?:\.\d+)?)\+?\s*years",

            r"(\d+(?:\.\d+)?)\+?\s*yrs",

            r"(\d+(?:\.\d+)?)\+?\s*year",

            r"experience\s*[:\-]?\s*(\d+(?:\.\d+)?)",

        ]

        highest = 0.0

        for pattern in patterns:

            matches = re.findall(pattern, text)

            for value in matches:

                try:

                    years = float(value)

                    highest = max(highest, years)

                except:

                    pass

        return highest

    # =====================================================
    # Certifications
    # =====================================================

    @classmethod
    def extract_certifications(
        cls,
        lines: List[str],
    ) -> List[str]:

        certifications = []

        for line in lines:

            lower = line.lower()

            if any(

                keyword in lower

                for keyword in cls.CERTIFICATION_KEYWORDS

            ):

                certifications.append(line)

        return certifications

    # =====================================================
    # Languages
    # =====================================================

    @classmethod
    def extract_languages(
        cls,
        text: str,
    ) -> List[str]:

        lower = text.lower()

        languages = []

        for language in cls.LANGUAGE_KEYWORDS:

            if language in lower:

                languages.append(language.title())

        return sorted(list(set(languages)))

    # =====================================================
    # Projects
    # =====================================================

    @classmethod
    def extract_projects(
        cls,
        lines: List[str],
    ) -> List[str]:

        projects = []

        capture = False

        stop_headers = {

            "education",

            "experience",

            "skills",

            "languages",

            "references",

        }

        for line in lines:

            lower = line.lower()

            if "projects" in lower:

                capture = True

                continue

            if capture:

                if lower in stop_headers:

                    break

                if len(line) > 3:

                    projects.append(line)

        return projects

    # =====================================================
    # Current Job Title
    # =====================================================

    @classmethod
    def extract_job_title(
        cls,
        lines: List[str],
    ) -> Optional[str]:

        titles = [

            "software engineer",

            "machine learning engineer",

            "data scientist",

            "ai engineer",

            "backend developer",

            "frontend developer",

            "full stack developer",

            "python developer",

            "web developer",

            "research assistant",

            "intern",

            "software developer",

            "data analyst",

            "devops engineer",

            "cloud engineer",

        ]

        for line in lines[:20]:

            lower = line.lower()

            for title in titles:

                if title in lower:

                    return title.title()

        return None

    # =====================================================
    # Company
    # =====================================================

    @classmethod
    def extract_company(
        cls,
        experience_lines: List[str],
    ) -> Optional[str]:

        for line in experience_lines:

            if "|" in line:

                parts = line.split("|")

                if len(parts) >= 2:

                    return parts[1].strip()

            if " at " in line.lower():

                return line

        return None

    # =====================================================
    # =====================================================
    # Main Extraction Function
    # =====================================================

    @classmethod
    def extract(
        cls,
        text: str,
    ):

        if not text or not text.strip():

            return {

                "candidate_name": "Unknown Candidate",

                "email": None,

                "phone": None,

                "linkedin": None,

                "github": None,

                "portfolio": None,

                "location": None,

                "degree": None,

                "university": None,

                "job_title": None,

                "company": None,

                "experience_years": 0,

                "experience": [],

                "projects": [],

                "certifications": [],

                "languages": [],

            }

        lines = cls.clean_lines(text)

        candidate_name = cls.extract_name(lines)

        email = cls.extract_email(text)

        phone = cls.extract_phone(text)

        linkedin = cls.extract_linkedin(text)

        github = cls.extract_github(text)

        portfolio = cls.extract_portfolio(text)

        location = cls.extract_location(lines)

        degree = cls.extract_degree(text)

        university = cls.extract_university(lines)

        experience = cls.extract_experience_section(lines)

        experience_years = cls.extract_experience_years(text)

        projects = cls.extract_projects(lines)

        certifications = cls.extract_certifications(lines)

        languages = cls.extract_languages(text)

        job_title = cls.extract_job_title(lines)

        company = cls.extract_company(experience)

        return {

            "candidate_name": candidate_name,

            "email": email,

            "phone": phone,

            "linkedin": linkedin,

            "github": github,

            "portfolio": portfolio,

            "location": location,

            "degree": degree,

            "university": university,

            "job_title": job_title,

            "company": company,

            "experience_years": experience_years,

            "experience": experience,

            "projects": projects,

            "certifications": certifications,

            "languages": languages,

        }        