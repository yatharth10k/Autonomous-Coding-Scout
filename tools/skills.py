import os
import yaml

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(TOOLS_DIR)
SKILLS_DIR = os.path.join(PROJECT_ROOT, "skills")

AVAILABLE_SKILLS = {}


def scan_skills()->dict:
    print(SKILLS_DIR)
    AVAILABLE_SKILLS.clear()
    if not os.path.isdir(SKILLS_DIR):
        return AVAILABLE_SKILLS
    for skill in os.listdir(SKILLS_DIR):
        skill_path=os.path.join(SKILLS_DIR, skill)
        if not os.path.isdir(skill_path):
            continue 
        skill_file=os.path.join(skill_path, "SKILL.md") 
        if not os.path.isfile(skill_file):
            continue
        with open(skill_file, 'r', encoding="utf-8") as f:
            lines=f.readlines()
        frontmatter=""
        inside=False
        for line in lines:
            if line.strip()=="---":
                if inside:
                    break
                inside=True
                continue
            if inside:
                frontmatter+=line
        try:
            metadata=yaml.safe_load(frontmatter)
        except yaml.YAMLError:
            continue
        AVAILABLE_SKILLS[metadata["name"]]={
            "name": metadata["name"],
            "description": metadata["description"],
            "path": skill_path,
        }
    return AVAILABLE_SKILLS



def list_skills()->dict:
    skills=[]
    for skill in AVAILABLE_SKILLS.values():
        skills.append({
            "name": skill["name"],
            "description": skill["description"],
        })  
    return {"skills": skills}




def load_skill(name: str)->dict:
    if name not in AVAILABLE_SKILLS:
        return {"error": "Skill not found."}
    skill=AVAILABLE_SKILLS[name]
    skill_path=skill["path"]
    skill_file=os.path.join(skill_path, "SKILL.md")
    with open(skill_file, 'r', encoding="utf-8") as f:
        content=f.read()
    files=[]
    for file in os.listdir(skill_path):
        if file!="SKILL.md":
            files.append(file)
    return {"content":content, "files": files,}
    



TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_skills",
            "description": (
                "Return the names and descriptions of all available skills. "
                "Use this to discover which skills are available before deciding "
                "whether to load one."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "load_skill",
            "description": (
                "Load the complete instructions for a skill."
                "Always call this tool before performing any task that matches an available skill."
                "The short description in the system prompt is only for discovery; the actual procedure is contained in the loaded skill."
                "Use this when one of the available skills matches the user's "
                "request. The returned content contains the complete skill "
                "instructions and a list of any bundled files."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": (
                            "The exact name of the skill to load."
                        ),
                    },
                },
                "required": [
                    "name",
                ],
            },
        },
    },
]