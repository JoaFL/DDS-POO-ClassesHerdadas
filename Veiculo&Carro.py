class Veiculo:
    def __init__(self, velocidade: int):
        self.velocidade = velocidade
        
    def mostrar_velocidade(self):
        print(f"Velocidade: {self.velocidade} km/h")
        return self.velocidade
    
class Carro(Veiculo):
    def abrir_porta(self):
        print("Porta aberta")
        
carro = Carro(120)
velocidade = carro.mostrar_velocidade()
carro.abrir_porta()