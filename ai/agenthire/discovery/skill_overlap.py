def skill_overlap(required_skills: list[str], agent_skills: list[str]) -> int:
    required = {skill.casefold() for skill in required_skills}
    if not required:
        return 0
    offered = {skill.casefold() for skill in agent_skills}
    return round(len(required & offered) / len(required) * 100)
