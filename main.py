from models.BoiEspecial import BoiEspecial
from models.Jurado import Jurado
from models.Competicao import Competicao

# Criando bois
caprichoso = BoiEspecial("Caprichoso", "Azul", "Coreografia Perfeita")
garantido = BoiEspecial("Garantido", "Vermelho", "Melhor Batucada")

# Criando jurados
jurados = [
    Jurado("Ana", 9.5, 9.0),
    Jurado("Carlos", 8.5, 9.2),
    Jurado("Bruno", 9.0, 9.0)
]

# Criando competição
competicao = Competicao(caprichoso, garantido, jurados)

competicao.somar_pontuacoes()
competicao.mostrar_campeao()