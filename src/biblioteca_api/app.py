from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

# Cadastro do Livro
class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int
    disponivel: bool

# Lista em memória
acervo: List[Livro] = []

# Cadastrar livro (POST)
@app.post("/livro")
def cadastrar_livro(livro: Livro):
    acervo.append(livro)
    return {"message": f"O livro {livro.titulo} foi adicionado ao acervo"}

# Listar todos os livros (GET)
@app.get("/livros")
def listar_livros():
    return acervo

# Buscar livro por título (GET)
@app.get("/livro/{titulo}")
def buscar_livro(titulo: str):
    for livro in acervo:
        if livro.titulo.lower() == titulo.lower():
            return livro
    return {"message": "Livro não encontrado"}

# Ver disponibilidade do Livro (GET)
@app.get("/livros/filtrar")
def filtrar_livros(disponivel: bool):
    filtrados = [livro for livro in acervo if livro.disponivel == disponivel]
    return filtrados

#  Endpoint 
@app.get("/livros/disponiveis/quantidade")
def contar_disponiveis():
    quantidade = sum(1 for livro in acervo if livro.disponivel)
    return {"quantidade_disponiveis": quantidade}