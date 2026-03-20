class NoJurado:
    def __init__(self, jurado):
        self.jurado = jurado
        self.esquerda = None
        self.direita = None


class ArvoreDeJurados:
    def __init__(self):
        self.raiz = None

    def adicionar_jurado(self, jurado):
        if self.raiz is None:
            self.raiz = NoJurado(jurado)
        else:
            self._inserir(self.raiz, jurado)

    def _inserir(self, no, jurado):
        if jurado.nome < no.jurado.nome:
            if no.esquerda is None:
                no.esquerda = NoJurado(jurado)
            else:
                self._inserir(no.esquerda, jurado)
        else:
            if no.direita is None:
                no.direita = NoJurado(jurado)
            else:
                self._inserir(no.direita, jurado)

    def percorrer_em_ordem(self):
        self._em_ordem(self.raiz)

    def _em_ordem(self, no):
        if no:
            self._em_ordem(no.esquerda)
            print(f"Jurado: {no.jurado.nome} | Notas: {no.jurado.avaliar()}")
            self._em_ordem(no.direita)