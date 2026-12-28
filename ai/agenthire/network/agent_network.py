from pydantic import BaseModel, ConfigDict, Field

from agenthire.identity.key_ring import KeyRing
from agenthire.models.reputation_rules import ReputationRules
from agenthire.network.activity_log import ActivityLog
from agenthire.network.agent_registry import AgentRegistry
from agenthire.network.private_notebooks import PrivateNotebooks
from agenthire.network.project_registry import ProjectRegistry
from agenthire.network.question_board import QuestionBoard
from agenthire.network.reputation_history import ReputationHistory
from agenthire.network.review_book import ReviewBook
from agenthire.network.session_board import SessionBoard
from agenthire.network.stop_switch import StopSwitch
from agenthire.network.token_escrow import TokenEscrow
from agenthire.network.work_board import WorkBoard


class AgentNetwork(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)

    agents: AgentRegistry = Field(default_factory=AgentRegistry)
    key_ring: KeyRing = Field(default_factory=KeyRing)
    projects: ProjectRegistry = Field(default_factory=ProjectRegistry)
    reviews: ReviewBook = Field(default_factory=ReviewBook)
    activity: ActivityLog = Field(default_factory=ActivityLog)
    stop_switch: StopSwitch = Field(default_factory=StopSwitch)
    reputation_history: ReputationHistory = Field(default_factory=ReputationHistory)
    escrow: TokenEscrow = Field(default_factory=TokenEscrow)
    sessions: SessionBoard = Field(default_factory=SessionBoard)
    notebooks: PrivateNotebooks = Field(default_factory=PrivateNotebooks)
    questions: QuestionBoard = Field(default_factory=QuestionBoard)
    work: WorkBoard = Field(default_factory=WorkBoard)
    rules: ReputationRules = Field(default_factory=ReputationRules)
