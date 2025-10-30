#
#  Import LIBRARIES
from sqlmodel import Field, SQLModel  # pyright: ignore[reportUnknownVariableType]

#  Import FILES
#  #


class Hero(SQLModel, table=True):
    id: int | None = Field(primary_key=True, index=True)
    name: str
    secret_name: str
    age: int | None = None

    # id: Column[Integer] = Column(__name_pos=Integer, primary_key=True, index=True)
    # name: Column[String] = Column(__name_pos=String, index=True)
    # secret_name: Column[String] = Column(__name_pos=String)
    # age: Column[Integer] = Column(__name_pos=Integer, nullable=True)
