
## Freely adapted for educational puprposes from:
[Day 1: Microservices Architecture: Why You Should Care. Nehemiah Kamolu](https://www.youtube.com/watch?v=kAgAb_0fNQM&list=PLdtwawCR2QjlCvbu2WJ-8EiJNHmJuprvT&index=2)  
[Day 2: Build a professional microservices workspace. Nehemiah Kamolu](https://www.youtube.com/watch?v=rUkLtIwqPFk&list=PLdtwawCR2QjlCvbu2WJ-8EiJNHmJuprvT&index=3)  
[Day 3: SQLModel and creating the first endpoints | Microservices project Nehemiah Kamolu](https://www.youtube.com/watch?v=YIEOMY_tJIw&list=PLdtwawCR2QjlCvbu2WJ-8EiJNHmJuprvT&index=8)  



##  Commands:
###  Create first microservice workspace
uv init --app services/user_service  
###  Add FastAPI to the workspace
uv add "fastapi[standard]" --package user_service  
###  Run the app
uv run --package user_service fastapi dev services/user_service/main.py --port 8001
###  Add SQLModel
uv add sqlmodel --package user_service 
