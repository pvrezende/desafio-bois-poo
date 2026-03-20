class Boi:
    def __init__(self, nome, cor):
        self.__nome = nome
        self.__cor = cor
        self.__pontuacao = 0.0

    def get_nome(self):
        return self.__nome

    def get_cor(self):
        return self.__cor

    def get_pontuacao(self):
        return self.__pontuacao

    def set_pontuacao(self, valor):
        self.__pontuacao = valor

    def adicionar_pontos(self, valor):
        self.__pontuacao += valor

    def mostrar_info(self):
        print(f"Boi: {self.__nome}")
        print(f"Cor: {self.__cor}")
        print(f"Pontuação: {self.__pontuacao}")