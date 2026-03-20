class Jurado:
    def __init__(self, nome, nota_caprichoso, nota_garantido):
        self.nome = nome
        self.nota_caprichoso = nota_caprichoso
        self.nota_garantido = nota_garantido

    def avaliar(self):
        return {
            "caprichoso": self.nota_caprichoso,
            "garantido": self.nota_garantido
        }