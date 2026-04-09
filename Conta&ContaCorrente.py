class Conta:
    def __init__(self, saldo: float):
        self.saldo = saldo
        
    def sacar(self, valor: float):
        if valor <= self.saldo:
            self.saldo -= valor
            print(f"Agora está com {self.saldo}")
        else:
            print(f"Não é possível sacar este valor: {valor}")
        
class ContaCorrente(Conta):
    def __init__(self, saldo: float, limite: float):
        super().__init__(saldo)
        self.limite = limite
        
    def sacar(self, valor: float):
        if valor <= (self.saldo + self.limite):
            self.saldo -= valor
            print(f"Agora está com {self.saldo}")
        else:
            print(f"Não é possível sacar este valor: {valor}, limite: {self.limite}")
            
            
# conta = Conta(100)
# conta.sacar(150)
            
contaCor = ContaCorrente(100, 50)
contaCor.sacar(120)