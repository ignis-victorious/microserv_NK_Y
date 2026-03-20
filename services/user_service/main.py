#  Import LIBRARIES
from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator, Sequence

#  Import FILES
from db.db import engine, get_session
from fastapi import Depends, FastAPI
from models.models import User, UserPublic
from sqlmodel import Session, SQLModel, select

# ______________________
#
#


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, Any]:
    SQLModel.metadata.create_all(bind=engine)
    yield


# app = FastAPI()
app = FastAPI(lifespan=lifespan)


@app.get(path="/")
def read_root() -> dict[str, str]:
    return {"Message": "Hello mum!"}


@app.get(path="/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "user-service"}


# {"id": 0, "name": "Erre", "email": "erre@erre.com", "password": "myerre"}
# {"id": 1, "name": "Esse", "email": "esse@erre.com", "password": "theesse"}
# @app.post(path="/users/")
@app.post(path="/users/", response_model=UserPublic)
def create_user(user: User, session: Session = Depends(dependency=get_session)) -> User:
    session.add(instance=user)
    session.commit()
    session.refresh(instance=user)
    return user


@app.get(path="/users/")
def read_users(session: Session = Depends(dependency=get_session)) -> Sequence[User]:
    users: Sequence[User] = session.exec(statement=select(User)).all()
    return users


# def main():# print("Hello from user-service!")

# # if __name__ == "__main__":# main()def main():
#     print("Hello from user-service!")


# if __name__ == "__main__":
#     main()
