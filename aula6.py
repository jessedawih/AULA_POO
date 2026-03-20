# Herança simples

class Veiculo:
    def __init__(self, marca):
        self.marca = marca

    def mover (self):
        return "Esta se movendo"

class Carro (Veiculo):
    def mover(self):
    return "o carro está andando na estrada"

class Bicicleta(Veiculo):
     def mover(self)
         return "A bicicleta está sendo pedalada"


        
 # Uso 
 c = Carro("Honda")
 b = Bicicleta("Caloi")
 d = Veiculo("Coisa")

 print(c.marca, "", c.mover())
 print(b.marca, "", b.mover())
 print(d.marca, "", d.mover())


#--------------------------------------------------------------------

clas