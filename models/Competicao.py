class Competicao:
    def __init__(self, boi_azul, boi_vermelho, jurados):
        self.boi_azul = boi_azul
        self.boi_vermelho = boi_vermelho
        self.jurados = jurados

    def somar_pontuacoes(self):
        for jurado in self.jurados:
            notas = jurado.avaliar()
            self.boi_azul.adicionar_pontos(notas["caprichoso"])
            self.boi_vermelho.adicionar_pontos(notas["garantido"])

    def mostrar_campeao(self):
        print("\n=== RESULTADO FINAL ===")

        self.boi_azul.mostrar_info()
        print("----------------------")
        self.boi_vermelho.mostrar_info()

        if self.boi_azul.get_pontuacao() > self.boi_vermelho.get_pontuacao():
            print("\n🏆 Campeão: Boi Caprichoso!")
        elif self.boi_vermelho.get_pontuacao() > self.boi_azul.get_pontuacao():
            print("\n🏆 Campeão: Boi Garantido!")
        else:
            print("\n🤝 Empate!")