from fastapi import FastAPI

app = FastAPI(title="API com FastAPI e TDD - DIO")

@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API com FastAPI e TDD 🚀"}