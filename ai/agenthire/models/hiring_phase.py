from enum import StrEnum


class HiringPhase(StrEnum):
    READING_BRIEF = "reading_brief"
    POSTING_JOBS = "posting_jobs"
    CHECKING_IDENTITIES = "checking_identities"
    RUNNING_TRIALS = "running_trials"
    PICKING_TEAM = "picking_team"
    WAITING_FOR_APPROVAL = "waiting_for_approval"
    APPROVED = "approved"
    FAILED = "failed"
