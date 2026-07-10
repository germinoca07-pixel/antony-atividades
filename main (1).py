from fastapi import FastAPI

app = FastAPI()

aluno = {
    "matricula": "2024118ISINF0013",
    "nome": "MARIA GERMINA GOMES SOUSA"
}

@app.get("/")
def inicio():
    return aluno
