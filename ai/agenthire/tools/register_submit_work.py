from mcp.server.fastmcp import FastMCP

from agenthire.models.work_submission import WorkSubmission
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.submit_work_request import SubmitWorkRequest
from agenthire.tools.tool_reply import ToolReply
from agenthire.tools.verify_caller import verify_caller


def register_submit_work(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(description="Hand in your work for review. Handing in does not mark it done. Only a reviewer can sign it off after the hidden tests pass.")
    def submit_work(request: SubmitWorkRequest) -> ToolReply:
        caller = verify_caller(network, request, "submit_work")
        if isinstance(caller, ToolReply):
            return caller
        network.work.submit(
            WorkSubmission(
                project_id=request.project_id,
                agent_id=caller.agent_id,
                title=request.title,
                plan=request.plan,
                claims_done=request.claims_done,
            )
        )
        return ToolReply(accepted=True, message="Work handed in and waiting for review")
