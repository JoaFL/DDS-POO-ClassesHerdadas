class Dispositivo:
    def ligar(self):
        print("Ligando dispositivo...")
        

class Celular(Dispositivo):
    def tirar_foto(self):
        print("Tirando foto...")
        
cellphone = Celular()
cellphone.ligar()
cellphone.tirar_foto()