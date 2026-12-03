#ex7
from exercicio_pratico4 import Carro
from exercicio_pratico4 import Moto


if __name__ == "__main__":
    #ex8
    carro1 = Carro('BYD', 'Dolphin', 4)
    carro2 = Carro('Porsche', '911', 2)
    carro3 = Carro('Volkswagen', 'Polo', 4)
    moto1 = Moto('Honda', 'CB500F', 'Esportiva')
    moto2 = Moto('Yamaha', 'MT-07', 'Esportiva')
    moto3 = Moto('Harley-Davidson', 'Street 750', 'Casual')

    #desafio extra para alterar o status dos veículos
    carro1.alterar_status()
    moto1.alterar_status()
    #ex9
    print(carro1)
    print(carro2)
    print(carro3)

    print(moto1)
    print(moto2)
    print(moto3)

