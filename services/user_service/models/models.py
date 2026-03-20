#
# Import LIBRARIES
from sqlmodel import Field, SQLModel

# Import FILES
# ______________________
#
# #


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    email: str
    password: str


class UserPublic(SQLModel):
    id: int
    name: str
    email: str
