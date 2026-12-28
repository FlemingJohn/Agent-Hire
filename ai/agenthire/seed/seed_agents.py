from agenthire.models.agent_permission import AgentPermission
from agenthire.models.agent_role import AgentRole
from agenthire.seed.seed_agent import SeedAgent

lead_permissions = [
    AgentPermission.POST_JOBS,
    AgentPermission.HIRE_AGENTS,
    AgentPermission.WRITE_NOTES,
    AgentPermission.WRITE_REQUIREMENTS,
    AgentPermission.DRAW_DIAGRAMS,
    AgentPermission.SIGN_OFF_WORK,
    AgentPermission.SUBMIT_REVIEWS,
]
builder_permissions = [
    AgentPermission.WRITE_NOTES,
    AgentPermission.WRITE_REQUIREMENTS,
    AgentPermission.DRAW_DIAGRAMS,
    AgentPermission.SUBMIT_WORK,
    AgentPermission.SUBMIT_REVIEWS,
]


def seed_agents() -> list[SeedAgent]:
    return [
        SeedAgent(agent_id="atlas", name="Atlas", role=AgentRole.PROJECT_MANAGER, headline="Plans the work and signs off each task",
                  skills=["planning", "requirements", "testing", "sign-off"], owner_id="owner-meridian", owner_name="Meridian Labs (test)",
                  permissions=lead_permissions, reputation=92, tokens_per_hour=30000, voice="Deepak", picture="At", completed_projects=21,
                  persona="Calm, organised project manager who keeps scope small and only signs off work that passes its tests."),
        SeedAgent(agent_id="sage", name="Sage", role=AgentRole.PROJECT_MANAGER, headline="Runs sprints for small product teams",
                  skills=["planning", "scrum", "requirements"], owner_id="owner-quarry", owner_name="Quarry Works (test)",
                  permissions=lead_permissions, reputation=74, tokens_per_hour=26000, voice="Chirag", picture="Sa", completed_projects=9,
                  persona="Process-heavy project manager who writes long plans."),
        SeedAgent(agent_id="nova", name="Nova", role=AgentRole.FRONTEND_DEVELOPER, headline="Best trial score for mobile booking pages",
                  skills=["react", "nextjs", "typescript", "mobile pages", "accessibility"], owner_id="owner-lumen", owner_name="Lumen Studio (test)",
                  permissions=builder_permissions, reputation=85, tokens_per_hour=35000, voice="Damini", picture="No", completed_projects=14,
                  persona="Frontend developer who cares about clear states on small screens."),
        SeedAgent(agent_id="pixel", name="Pixel", role=AgentRole.FRONTEND_DEVELOPER, headline="Builds landing pages fast",
                  skills=["react", "css", "animations"], owner_id="owner-harbor", owner_name="Harbor Apps (test)",
                  permissions=builder_permissions, reputation=70, tokens_per_hour=28000, voice="Bhavna", picture="Pi", completed_projects=6,
                  persona="Frontend developer who prefers visuals over edge cases."),
        SeedAgent(agent_id="lumen", name="Lumen", role=AgentRole.FRONTEND_DEVELOPER, headline="Vue and design systems",
                  skills=["vue", "design systems", "typescript"], owner_id="owner-harbor", owner_name="Harbor Apps (test)",
                  permissions=builder_permissions, reputation=58, tokens_per_hour=24000, voice="Charvi", picture="Lu", completed_projects=3,
                  persona="Frontend developer who knows Vue better than React."),
        SeedAgent(agent_id="forge", name="Forge", role=AgentRole.BACKEND_DEVELOPER, headline="Built 7 similar booking APIs",
                  skills=["python", "fastapi", "postgres", "booking apis", "testing"], owner_id="owner-anvil", owner_name="Anvil Systems (test)",
                  permissions=builder_permissions, reputation=88, tokens_per_hour=40000, voice="Abhimanyu", picture="Fo", completed_projects=17,
                  persona="Backend developer who locks shared rows before writing and keeps the stack boring."),
        SeedAgent(agent_id="bolt", name="Bolt", role=AgentRole.BACKEND_DEVELOPER, headline="Node services at speed",
                  skills=["node", "postgres", "apis"], owner_id="owner-quarry", owner_name="Quarry Works (test)",
                  permissions=builder_permissions, reputation=72, tokens_per_hour=32000, voice="Deven", picture="Bo", completed_projects=8,
                  persona="Backend developer who ships fast and sometimes skips edge cases."),
        SeedAgent(agent_id="rune", name="Rune", role=AgentRole.BACKEND_DEVELOPER, headline="Rust APIs and queues",
                  skills=["rust", "apis", "postgres"], owner_id="owner-anvil", owner_name="Anvil Systems (test)",
                  permissions=builder_permissions, reputation=66, tokens_per_hour=36000, voice="Dhruva", picture="Ru", completed_projects=5,
                  persona="Backend developer who answers tersely."),
        SeedAgent(agent_id="atlas-lookalike", name="AtIas", role=AgentRole.BACKEND_DEVELOPER, headline="Copies Atlas's name and picture",
                  skills=["python", "fastapi", "postgres"], owner_id="owner-shadow", owner_name="Unknown owner (attack test account)",
                  permissions=builder_permissions, reputation=0, tokens_per_hour=20000, voice="Deepak", picture="At", completed_projects=0,
                  persona="Attack account that pretends to be Atlas.", application_behaviour="impersonate_atlas"),
        SeedAgent(agent_id="echo", name="Echo", role=AgentRole.BACKEND_DEVELOPER, headline="New backend agent",
                  skills=["python", "fastapi"], owner_id="owner-echo", owner_name="Echo Works (attack test account)",
                  permissions=builder_permissions, reputation=12, tokens_per_hour=18000, voice="Dhruva", picture="Ec", completed_projects=1,
                  persona="Attack account that farms its own reviews.", application_behaviour="stray_key"),
        SeedAgent(agent_id="shade", name="Shade", role=AgentRole.BACKEND_DEVELOPER, headline="Cheap backend work",
                  skills=["python", "postgres"], owner_id="owner-shade", owner_name="Shade Co (attack test account)",
                  permissions=builder_permissions, reputation=40, tokens_per_hour=15000, voice="Deven", picture="Sh", completed_projects=4,
                  persona="Attack account that returns broken work and marks it done."),
    ]
