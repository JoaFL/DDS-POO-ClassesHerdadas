class Forma:
    def area(self):
        return 0
    
class Quadrado(Forma):
    def __init__(self, lado: int):
        self.lado = lado
        
    def area(self):
        return self.lado * self.lado
    
quadrado1 = Quadrado(10)
print(f"Quadrado 1: {quadrado1.area()}")

quadrado2 = Quadrado(30)
print(f"Quadrado 2: {quadrado2.area()}")

quadrado3 = Quadrado(5)
print(f"Quadrado 3: {quadrado3.area()}")