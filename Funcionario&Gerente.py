class Funcionario:
    def __init__(self, salario: float):
        self.salario = salario
        
    def calcular_bonus(self, porcentagem: int = 10):
        bonus = self.salario * (porcentagem / 100)
        return bonus
    
class Gerente(Funcionario):
    def calcular_bonus(self):
        return super().calcular_bonus(20)
    
funcionario = Funcionario(5000)
print(f"Bônus do funcionário: R${funcionario.calcular_bonus():.2f}")

gerente = Gerente(5000)
print(f"Bônus do gerente: R${gerente.calcular_bonus():.2f}")