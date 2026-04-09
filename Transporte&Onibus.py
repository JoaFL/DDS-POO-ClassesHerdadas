class Transporte:
    def mover(self):
        print("Movendo")
        
class Onibus(Transporte):
    def mover(self):
        print("Andando na estrada")
        
    
onibus = Onibus()
onibus.mover()