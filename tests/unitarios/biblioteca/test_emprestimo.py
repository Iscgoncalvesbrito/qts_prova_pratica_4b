
import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

@pytest.mark.parametrize(
        
    "dias_atraso, perfil_leitor, valor_esperado",
    [
        (-1, "professor", 0.0),
        (0, "professor", 0.0),
        (1, "professor", 5),
        (7, "professor", 25),
        (8, "professor", 29),


        (4, "professor", 3.0),
        (4, "PROFESSOR", 3.0),
        (10, "funcionario", 28.0),
        (25, "aluno", 60)

    ],
)

def test_calcular_multa_atraso(dias_atraso, perfil_leitor, valor_esperado):
    assert calcular_multa_atraso(dias_atraso, perfil_leitor) == valor_esperado


