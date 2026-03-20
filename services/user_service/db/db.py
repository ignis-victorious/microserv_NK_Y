#
#  Import LIBRARIES
from typing import Any, Generator

from sqlalchemy import Engine
from sqlmodel import Session, create_engine

# Import FILES# ______________________
#

engine: Engine = create_engine(url="sqlite:///database.db", connect_args={"check_same_thread": False})


def get_session() -> Generator[Session, Any]:
    with Session(bind=engine) as sesssion:
        yield sesssion
