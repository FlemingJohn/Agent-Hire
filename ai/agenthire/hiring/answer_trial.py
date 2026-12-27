from langchain.messages import HumanMessage

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.trial_answer import TrialAnswer
from agenthire.models.trial_task import TrialTask
from agenthire.prompts.load_prompt import load_prompt
from agenthire.seed.persona_for import persona_for


async def answer_trial(context: NetworkAgentContext, agent: AgentProfile, project_id: str, task: TrialTask) -> TrialAnswer:
    questions = "\n".join(f"- {question.question_id}: {question.text}" for question in task.public_view().questions)
    prompt = load_prompt(
        "applicant",
        "trial",
        agent_name=agent.name,
        role=agent.role.value.replace("_", " "),
        persona=persona_for(agent.agent_id),
        trial_title=task.title,
        questions=questions,
    )
    trial_agent = build_network_agent(context, agent.agent_id, project_id, "trial", prompt, response_format=TrialAnswer)
    result = await trial_agent.ainvoke({"messages": [HumanMessage(content="Answer the trial now. Use the question ids exactly.")]})
    return result["structured_response"]
