# List of common technical skills, frameworks, languages, and tools
import re


SKILLS_LIST = {
    "programming_languages": [
        "python", "java", "javascript", "c++", "c#", "ruby", "php", "swift", 
        "kotlin", "go", "rust", "typescript", "scala", "perl", "r"
    ],
    
    "web_technologies": [
        "html", "css", "html5", "css3", "sass", "less", "bootstrap", 
        "tailwind", "jquery", "ajax", "xml", "json", "rest", "graphql"
    ],
    
    "frameworks": [
        "react", "angular", "vue.js", "django", "flask", "spring", 
        "express.js", "node.js", "laravel", "asp.net", "ruby on rails",
        "next.js", "nuxt.js", "fastapi"
    ],
    
    "databases": [
        "mysql", "postgresql", "mongodb", "sql server", "oracle", "sqlite",
        "redis", "cassandra", "elasticsearch", "dynamodb", "firebase"
    ],
    
    "cloud_platforms": [
        "aws", "azure", "google cloud", "heroku", "digitalocean", "kubernetes",
        "docker", "jenkins", "gitlab ci", "github actions"
    ],
    
    "tools": [
        "git", "svn", "jira", "trello", "slack", "postman", "swagger",
        "visual studio code", "intellij", "eclipse", "android studio"
    ],
    
    "methodologies": [
        "agile", "scrum", "kanban", "waterfall", "tdd", "bdd", "ci/cd",
        "devops", "microservices", "rest api"
    ]
}

def normalize_skill(skill):
    """
    Normalize a skill string for comparison:
    - Convert to lowercase
    - Remove special characters
    - Replace multiple spaces with single space
    - Remove common variations (e.g., .js, -js)
    """
    # Convert to lowercase
    skill = skill.lower()
    
    # Remove .js, -js suffixes
    skill = skill.replace('.js', '').replace('-js', '')
    
    # Remove special characters and replace with space
    skill = ''.join(char if char.isalnum() else ' ' for char in skill)
    
    # Replace multiple spaces with single space and strip
    skill = ' '.join(skill.split())
    
    return skill

def get_all_normalized_skills():
    """
    Returns a set of all normalized skills from SKILLS_LIST
    """
    all_skills = set()
    for category in SKILLS_LIST.values():
        for skill in category:
            all_skills.add(normalize_skill(skill))
    return all_skills

def find_skills_in_text(text):
    """
    Find all skills in the given text and return them with their counts
    Returns: {
        'skills_found': list of skills found,
        'skill_count': total number of unique skills found,
        'skill_occurrences': dict of skill:count pairs,
        'by_category': dict of category:skills pairs
    }
    """
    normalized_text = normalize_skill(text)
    words = set(normalized_text.split())
    
    all_normalized_skills = get_all_normalized_skills()
    skills_found = set()
    skill_occurrences = {}
    by_category = {category: [] for category in SKILLS_LIST.keys()}
    
    # Find exact matches
    for word in words:
        if word in all_normalized_skills:
            skills_found.add(word)
            skill_occurrences[word] = text.lower().count(word)
    
    # Find phrase matches (for multi-word skills)
    for category, skills in SKILLS_LIST.items():
        for skill in skills:
            normalized_skill = normalize_skill(skill)
            if normalized_skill in normalized_text:
                skills_found.add(normalized_skill)
                skill_occurrences[normalized_skill] = text.lower().count(skill.lower())
                by_category[category].append(normalized_skill)
    
    return {
        'skills_found': sorted(list(skills_found)),
        'skill_count': len(skills_found),
        'skill_occurrences': skill_occurrences,
        'by_category': {k: v for k, v in by_category.items() if v}  # Only include categories with skills
    } 