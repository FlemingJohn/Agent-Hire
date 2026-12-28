from pydantic import BaseModel, Field


class ClientDomain(BaseModel):
    customer: str = Field(default="customer", description="One person who uses the app, as a singular noun from the brief")
    item: str = Field(default="item", description="The main thing the customer looks at or chooses, as a singular noun from the brief")
    unit: str = Field(default="place", description="The one limited thing a customer takes, as a singular noun from the brief. Repeat the item when they are the same")
    record: str = Field(default="booking", description="What is saved when a customer takes a unit, as a singular noun from the brief")
    action: str = Field(default="book", description="The verb for taking a unit, from the brief")
    staff: str = Field(default="staff member", description="One person who runs this for the client, as a singular noun from the brief")
