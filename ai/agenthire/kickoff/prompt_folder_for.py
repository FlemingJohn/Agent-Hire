from agenthire.models.agent_role import AgentRole


def prompt_folder_for(role: AgentRole) -> str:
    return {
        AgentRole.PROJECT_MANAGER: "atlas",
        AgentRole.FRONTEND_DEVELOPER: "nova",
        AgentRole.BACKEND_DEVELOPER: "forge",
    }[role]
