#
#  Import LIBRARIES
# import uvicorn
from typing import Generator, Sequence

import uvicorn
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import Engine
from sqlmodel import Session, SQLModel, create_engine, select

#  Import FILES
from models.schema import Hero, HeroMissionLink, Mission, Team

#  #


# FastAPI app
app: FastAPI = FastAPI()


# Database setup
DATABASE_URL: str = "sqlite:///./database.db"
engine: Engine = create_engine(url=DATABASE_URL, connect_args={"check_same_thread": False})
SQLModel.metadata.create_all(bind=engine)


# Dependency
def get_session() -> Generator[Session, None, None]:
    with Session(bind=engine) as session:
        yield session


# Create Root endpoint
@app.get(path="/")
def home() -> dict[str, str]:
    return {"Message": "This is root!"}


# Create a Hero
@app.post(path="/heroes/", response_model=Hero)
def create_hero(hero: Hero, session: Session = Depends(dependency=get_session)) -> Hero:
    session.add(instance=hero)
    session.commit()
    session.refresh(instance=hero)
    return hero


# Read all heroes
@app.get(path="/heroes/", response_model=list[Hero])
def read_heroes(skip: int = 0, limit: int = 10, session: Session = Depends(dependency=get_session)) -> Sequence[Hero]:
    heroes: Sequence[Hero] = session.exec(statement=select(Hero).offset(offset=skip).limit(limit=limit)).all()
    return heroes


# # Read a hero by ID
# @app.get(path="/heroes/{hero_id}", response_model=Hero)
# def read_hero(hero_id: int, session: Session = Depends(dependency=get_session)) -> Hero:
#     hero: Hero | None = session.get(entity=Hero, ident=hero_id)
#     if not hero:
#         raise HTTPException(status_code=404, detail="Hero not found")
#     return hero


# Update a Hero
@app.put(path="/heroes/{hero_id}", response_model=Hero)
def update_hero(hero_id: int, hero_data: Hero, session: Session = Depends(dependency=get_session)) -> Hero:
    hero: Hero | None = session.get(entity=Hero, ident=hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    # Update the hero's attributes
    for field, value in hero_data.model_dump().items():
        setattr(hero, field, value)

    session.commit()
    session.refresh(instance=hero)
    return hero


# Delete a Hero
@app.delete(path="/heroes/{hero_id}", response_model=Hero)
def delete_hero(hero_id: int, session: Session = Depends(dependency=get_session)) -> Hero:
    hero: Hero | None = session.get(entity=Hero, ident=hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")

    session.delete(instance=hero)
    session.commit()
    return hero


# Create Mission
@app.post(path="/missions/", response_model=Mission)
def create_mission(mission: Mission, session: Session = Depends(dependency=get_session)) -> Mission:
    session.add(instance=mission)
    session.commit()
    session.refresh(instance=mission)
    return mission


# Assign Hero to Mission (Many-to-Many)
@app.put(path="/missions/{mission_id}/heroes/{hero_id}", response_model=Mission)
def assign_hero_to_mission(
    mission_id: int, hero_id: int, session: Session = Depends(dependency=get_session)
) -> Mission:
    hero: Hero | None = session.get(entity=Hero, ident=hero_id)
    mission: Mission | None = session.get(entity=Mission, ident=mission_id)
    if not hero or not mission:
        raise HTTPException(status_code=404, detail="Hero or Mission not found")
    hero_mission_link: HeroMissionLink = HeroMissionLink(hero_id=hero_id, mission_id=mission_id)
    session.add(instance=hero_mission_link)
    session.commit()
    return mission


# Read Hero with relationships
@app.get(path="/heroes/{hero_id}", response_model=Hero)
def read_hero(hero_id: int, session: Session = Depends(dependency=get_session)) -> Hero:
    hero: Hero | None = session.get(entity=Hero, ident=hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero


# Read Team with Heroes
@app.get(path="/teams/{team_id}", response_model=Team)
def read_team(team_id: int, session: Session = Depends(dependency=get_session)) -> Team:
    team: Team | None = session.get(entity=Team, ident=team_id)
    if not team:
        raise HTTPException(status_code=404, detail="Team not found")
    return team


if __name__ == "__main__":
    uvicorn.run(app=app, host="127.0.0.1", port=8000)
#
#  Import LIBRARIES
#  Import FILES
#  #

# if __name__ == "__main__":
#     main()
