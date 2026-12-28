from langchain.messages import HumanMessage
from langgraph.runtime import Runtime

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.kickoff.choose_question import choose_question
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_plan import kickoff_plan
from agenthire.kickoff.kickoff_state import KickoffState
from agenthire.kickoff.meeting_briefing_for import meeting_briefing_for
from agenthire.kickoff.speak_with_cut_in import speak_with_cut_in
from agenthire.kickoff.spoken_reply import spoken_reply
from agenthire.kickoff.step_prompt import step_prompt


async def take_step_node(state: KickoffState, runtime: Runtime[KickoffContext]) -> dict:
    network = runtime.context.network
    project = network.projects.get(state["project_id"])
    plan = kickoff_plan()
    step = plan[state["step_index"]]
    agent_id = next(member.agent_id for member in project.team if member.role == step.role)
    network.sessions.change(project.project_id, speaking_agent_id=agent_id)
    agent = build_network_agent(
        runtime.context,
        agent_id,
        project.project_id,
        step.prompt_name,
        step_prompt(network, step, agent_id),
        tools=await runtime.context.tool_source.tools(),
    )
    briefing = meeting_briefing_for(network, project.project_id, agent_id)
    result = await agent.ainvoke({"messages": [HumanMessage(content=briefing.as_message())]})
    if network.stop_switch.is_stopped(project.project_id):
        network.sessions.change(project.project_id, speaking_agent_id="")
        return {"next_step": "take_step"}
    text = spoken_reply(result["messages"])
    speaker = network.agents.get(agent_id)
    question = await choose_question(runtime.context, project.project_id, state["step_index"], agent_id, text) if text else None
    if question:
        await speak_with_cut_in(runtime.context, project.project_id, state["step_index"], agent_id, text, question)
    elif text:
        network.sessions.add_turn(project.project_id, speaker.agent_id, speaker.name, text)
        await runtime.context.speaker.say(project.project_id, speaker.agent_id, text)
    following = state["step_index"] + 1
    return {"step_index": following, "next_step": "take_step" if following < len(plan) else "finish"}
