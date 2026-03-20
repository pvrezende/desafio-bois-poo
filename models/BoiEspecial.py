from models.Boi import Boi

class BoiEspecial(Boi):
    def __init__(self, nome, cor, categoria_especial):
        super().__init__(nome, cor)
        self.__categoria_especial = categoria_especial

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Categoria Especial: {self.__categoria_especial}")