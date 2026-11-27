
import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

@pytest.mark.parametrize(
        
    "dias_atraso, valor_esperado",
    [
        (0, 0.0),
        (1, 1.50),
        (7, 10.50),
        (8, 12)
    ],
)
def test_calcular_multa_atraso(dias_atraso, valor_esperado):
    pass

# calcular_multa_atraso(dias_atraso) == valor_esperado
