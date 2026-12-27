from agenthire.language_model.azure_model_source import AzureModelSource
from server.create_application import create_application

application = create_application(AzureModelSource())
