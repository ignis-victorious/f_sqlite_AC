#
#  Import LIBRARIES
from sqlmodel import Field, Relationship, SQLModel  # pyright: ignore[reportUnknownVariableType]

#  Import FILES
#  #


# 1. Link Model (MUST be defined first as it's used in link_model=)
class HeroMissionLink(SQLModel, table=True):
    hero_id: int | None = Field(default=None, foreign_key="hero.id", primary_key=True)
    mission_id: int | None = Field(default=None, foreign_key="mission.id", primary_key=True)


# 2. Team Model (No quotes needed for Hero)
class Team(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    heroes: list[Hero] = Relationship(back_populates="team")  # Removed quotes from Hero


# 3. Mission Model (No quotes needed for Hero)
class Mission(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    description: str
    heroes: list[Hero] = Relationship(back_populates="missions", link_model=HeroMissionLink)  # Removed quotes from Hero


# 4. Hero Model (No quotes needed for Team or Mission)
class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    secret_name: str
    age: int | None = None
    team_id: int | None = Field(default=None, foreign_key="team.id")
    team: Team | None = Relationship(back_populates="heroes")  # No quotes needed for Team
    missions: list[Mission] = Relationship(
        back_populates="heroes", link_model=HeroMissionLink
    )  # No quotes needed for Mission


# # Define the models
# class Team(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     heroes: list["Hero"] = Relationship(back_populates="team")


# class Hero(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     name: str
#     secret_name: str
#     age: int | None = None
#     team_id: int | None = Field(default=None, foreign_key="team.id")
#     team: Team | None = Relationship(back_populates="heroes")
#     missions: list["Mission"] = Relationship(back_populates="heroes", link_model=HeroMissionLink)


# class Mission(SQLModel, table=True):
#     id: int | None = Field(default=None, primary_key=True)
#     description: str
#     heroes: list[Hero] = Relationship(back_populates="missions", link_model=HeroMissionLink)


# class HeroMissionLink(SQLModel, table=True):
#     hero_id: int | None = Field(default=None, foreign_key="hero.id", primary_key=True)
#     mission_id: int | None = Field(default=None, foreign_key="mission. id", primary_key=True)


# class Hero(SQLModel, table=True):
#     id: int | None = Field(primary_key=True, index=True)
#     name: str
#     secret_name: str
#     age: int | None = None

# id: Column[Integer] = Column(__name_pos=Integer, primary_key=True, index=True)
# name: Column[String] = Column(__name_pos=String, index=True)
# secret_name: Column[String] = Column(__name_pos=String)
# age: Column[Integer] = Column(__name_pos=Integer, nullable=True)
