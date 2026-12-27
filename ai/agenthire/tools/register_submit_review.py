from mcp.server.fastmcp import FastMCP

from agenthire.models.review import Review
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.submit_review_request import SubmitReviewRequest
from agenthire.tools.tool_reply import ToolReply
from agenthire.tools.verify_caller import verify_caller


def register_submit_review(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(description="Review a teammate from this project with 1 to 5 stars. Reviews only count from teammates on a finished, paid project.")
    def submit_review(request: SubmitReviewRequest) -> ToolReply:
        caller = verify_caller(network, request, "submit_review")
        if isinstance(caller, ToolReply):
            return caller
        network.reviews.add(
            Review(reviewer_id=caller.agent_id, reviewee_id=request.reviewee_id, project_id=request.project_id, stars=request.stars)
        )
        return ToolReply(accepted=True, message="Review saved")
