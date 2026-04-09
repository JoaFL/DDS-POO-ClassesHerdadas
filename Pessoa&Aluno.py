class Pessoa:
    def __init__(self, nome: str, idade: int):
        self.nome = nome
        self.idade = idade
    
    def apresentar(self):
        return f"Nome: {self.nome}; \nIdade: {self.idade}"
    
    
class Aluno(Pessoa):
    def __init__(self, nome: str, idade: int, nota: float):
        super().__init__(nome, idade)
        self.nota = nota
        
    def apresentar(self):
        texto = super().apresentar()
        return f"{texto}; \nNota: {self.nota}."
    
aluno = Aluno("Erick", 17, 10)
print(aluno.apresentar())