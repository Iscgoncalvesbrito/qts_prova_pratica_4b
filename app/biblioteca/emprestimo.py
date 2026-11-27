

LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00
TETO_MAXIMO_MULTA = 60.0


FATOR_PAGAMENTO_PERFIL = {
    "aluno": 1.0,
    "funcionario": 0.80,
    "professor": 0.50
}


def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    """Calcula a multa por atraso aplicando regras de dias, dicionário de perfis e teto máximo."""
    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= LIMITE_ATRASO_LEVE:
        multa = dias_atraso * VALOR_DIARIA_LEVE

    else:
        multa = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE

    perfil = perfil_leitor.strip().lower() if perfil_leitor else "aluno"
    fator_desconto = FATOR_PAGAMENTO_PERFIL.get(perfil, 1.0)
    multa_com_desconto = multa * fator_desconto
    multa_final = min(multa_com_desconto, TETO_MAXIMO_MULTA)

    return round(multa_final, 2)
