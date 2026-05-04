class Veiculo:
    """Classe base para representar um veículo."""
    
    def __init__(self, marca, modelo, ano):
        """
        Inicializa um veículo.
        
        Args:
            marca (str): Marca do veículo
            modelo (str): Modelo do veículo
            ano (int): Ano de fabricação
        """
        self.__marca = marca
        self.__modelo = modelo
        self.__ano = ano

    @property
    def marca(self):
        """Retorna a marca do veículo."""
        return self.__marca

    @property
    def modelo(self):
        """Retorna o modelo do veículo."""
        return self.__modelo

    @property
    def ano(self):
        """Retorna o ano do veículo."""
        return self.__ano

    def descrever(self):
        """Retorna uma descrição do veículo."""
        return f'{self.__marca} {self.__modelo} ({self.__ano})'

    def __str__(self):
        """Representação em string do veículo."""
        return self.descrever()


class Carro(Veiculo):
    """Classe para representar um carro."""
    
    def __init__(self, marca, modelo, ano, num_portas):
        """
        Inicializa um carro.
        
        Args:
            marca (str): Marca do carro
            modelo (str): Modelo do carro
            ano (int): Ano de fabricação
            num_portas (int): Número de portas
        """
        super().__init__(marca, modelo, ano)
        self.__num_portas = num_portas

    @property
    def num_portas(self):
        """Retorna o número de portas."""
        return self.__num_portas

    def descrever(self):
        """Retorna uma descrição do carro incluindo o número de portas."""
        base = super().descrever()
        return f'{base} | {self.__num_portas} portas'


class Moto(Veiculo):
    """Classe para representar uma motocicleta."""
    
    def __init__(self, marca, modelo, ano, cilindradas):
        """
        Inicializa uma moto.
        
        Args:
            marca (str): Marca da moto
            modelo (str): Modelo da moto
            ano (int): Ano de fabricação
            cilindradas (int): Cilindradas do motor
        """
        super().__init__(marca, modelo, ano)
        self.__cilindradas = cilindradas

    @property
    def cilindradas(self):
        """Retorna as cilindradas do motor."""
        return self.__cilindradas

    def descrever(self):
        """Retorna uma descrição da moto incluindo as cilindradas."""
        base = super().descrever()
        return f'{base} | {self.__cilindradas}cc'


if __name__ == '__main__':
    # --- Testes ---
    c = Carro('Toyota', 'Corolla', 2023, 4)
    m = Moto('Honda', 'CG 160', 2022, 160)

    print(c)
    print(m)
    print(c.marca)
    print(isinstance(c, Veiculo))
    print(isinstance(m, Carro))