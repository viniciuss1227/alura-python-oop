#ex5
from veiculo import Carro

carro1 = Carro(marca='Chevrolet', modelo='Onix', cor='Preto')
carro2 = Carro(marca='Honda', modelo='Civic', cor='Branco')
carro3 = Carro(marca='Hyundai', modelo='HB20', cor='Preto')

print(carro1.ligar())

#ex6
print(f'Carro1: {carro1.marca} | Modelo: {carro1.modelo} | Cor: {carro1.cor}' )
print(f'Carro2: {carro2.marca} | Modelo: {carro2.modelo} | Cor: {carro2.cor}')
print(f'Carro3: {carro3.marca} | Modelo: {carro3.modelo} | Cor: {carro3.cor}')
