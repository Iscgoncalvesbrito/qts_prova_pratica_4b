
import pytest

from app.biblioteca.emprestimo import calcular_multa_atraso

@pytest.mark.parametrize(
        
    "dias_atraso, perfil_leitor, valor_esperado",
    [
        (-1, "professor", 0.0),
        (0, "professor", 0.0),
        (1, "professor", 1.50),
        (7, "professor", 10.50),
        (8, "professor", 29),


        (4, "professor", 6),
        (4, "PROFESSOR", 6),
        (10, "funcionario", 35),
        (25, "aluno", 80)

    ],
)

def test_calcular_multa_atraso(dias_atraso, perfil_leitor, valor_esperado):
    assert calcular_multa_atraso(dias_atraso, perfil_leitor) == valor_esperado


