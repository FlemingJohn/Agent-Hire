from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource
from server.create_application import create_application

application = create_application(RehearsalModelSource(), rehearsal=True)
