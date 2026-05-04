from veiculo import Veiculo, Carro, Moto

v1 = Carro('Fiat', 'Mobi', 2016, 4)
v2 = Moto('KTM', '1290 Super Duke', 2013, 1290)
v3 = Carro('Fiat', 'Uno', 2010, 4)

garagem = [v1, v2, v3]

for v in garagem:
    print(v)

carros = [v for v in garagem if isinstance(v, Carro)]
motos = [v for v in garagem if isinstance(v, Moto)]
print(f'Carros na garagem: {len(carros)} | Motos na garagem: {len(motos)}')
