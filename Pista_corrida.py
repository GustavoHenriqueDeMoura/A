class Veiculo():
    def __init__(self, placa, cor, tanque, odometro, rendimento, desenho):
        self.placa = placa
        self.cor = cor
        self.tanque = tanque
        self.odometro = odometro
        self.rendimento = rendimento
        self.desenho = desenho

class Pista():
    def __init__(self, extensao, veiculo):
        self.extensao = extensao
        self.veiculo = veiculo