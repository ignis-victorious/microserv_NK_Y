

## Import LIBRARIESfrom contextlib import asynccontextmanagerfrom typing import Any, AsyncGenerator, Sequence
from fastapi import FastAPI
# Depends
# from sqlmodel import Session, SQLModel, select
# from .models.models import User
# Import FILESfrom .db.db 
# import engine, get_session
# ______________________##
# uv run --package user-service fastapi dev services/user-service/main.py --port 8001

# @asynccontextmanagerasync 
# def lifespan(app: FastAPI) -> AsyncGenerator[None, Any]: 
#     SQLModel.metadata.create_all(bind=engine) 
#     yield

app = FastAPI()
# app = FastAPI(lifespan=lifespan)

@app.get(path="/")
def read_root() -> dict[str, str]: return {"Message": "Hello mum!"}

@app.get(path="/health")
def health_check() -> dict[str, str]: return {"status": "ok", "service": "user-service"}

# @app.get(path="/users/")
# def create_user(user: User, session: Session = Depends(dependency=get_session)) -> User: session.add(instance=user) session.commit() session.refresh(instance=user) return user

# @app.get(path="/users/")
# def read_users(session: Session = Depends(dependency=get_session)) -> Sequence[User]: users: Sequence[User] = session.exec(statement=select(User)).all() return users

# def main():# print("Hello from user-service!")

# # if __name__ == "__main__":# main()def main():
#     print("Hello from user-service!")


# if __name__ == "__main__":
#     main()
