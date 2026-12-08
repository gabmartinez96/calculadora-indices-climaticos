from datetime import date
from math import isfinite
from typing import Iterable


CAMPOS_OBRIGATORIOS = ("data", "precipitacao_mm", "tmin_c", "tmax_c")


def calcular_indices(observacoes: Iterable[dict[str, str]]) -> dict[str, float | int]:
    registros = []
    datas = set()

    for numero_linha, observacao in enumerate(observacoes, start=2):
        if None in observacao:
            raise ValueError(f"Número de campos inválido na linha {numero_linha}.")

        try:
            dia = date.fromisoformat(observacao["data"].strip())
            precipitacao = float(observacao["precipitacao_mm"])
            tmin = float(observacao["tmin_c"])
            tmax = float(observacao["tmax_c"])
        except (KeyError, AttributeError, TypeError, ValueError) as erro:
            raise ValueError(f"Dados inválidos na linha {numero_linha}.") from erro

        if not all(isfinite(valor) for valor in (precipitacao, tmin, tmax)):
            raise ValueError(f"Dados inválidos na linha {numero_linha}: use números finitos.")
        if precipitacao < 0:
            raise ValueError(f"Precipitação não pode ser negativa na linha {numero_linha}.")
        if tmin > tmax:
            raise ValueError(f"Tmin não pode ser maior que Tmax na linha {numero_linha}.")
        if dia in datas:
            raise ValueError(f"Data duplicada na linha {numero_linha}: {dia.isoformat()}.")

        datas.add(dia)
        registros.append((dia, precipitacao, tmin, tmax))

    if not registros:
        raise ValueError("O arquivo não contém observações.")

    registros.sort(key=lambda registro: registro[0])
    precipitacoes = [registro[1] for registro in registros]
    amplitudes = [registro[3] - registro[2] for registro in registros]

    maior_sequencia_seca = maior_sequencia_chuvosa = 0
    sequencia_seca = sequencia_chuvosa = 0
    dia_anterior = None

    for dia, precipitacao, _, _ in registros:
        if dia_anterior is None or (dia - dia_anterior).days != 1:
            sequencia_seca = sequencia_chuvosa = 0

        if precipitacao < 1:
            sequencia_seca += 1
            sequencia_chuvosa = 0
        else:
            sequencia_chuvosa += 1
            sequencia_seca = 0

        maior_sequencia_seca = max(maior_sequencia_seca, sequencia_seca)
        maior_sequencia_chuvosa = max(maior_sequencia_chuvosa, sequencia_chuvosa)
        dia_anterior = dia

    return {
        "PRCPTOT (mm)": sum(p for p in precipitacoes if p >= 1),
        "RX1day (mm)": max(precipitacoes),
        "CDD (dias)": maior_sequencia_seca,
        "CWD (dias)": maior_sequencia_chuvosa,
        "TXx (°C)": max(registro[3] for registro in registros),
        "TNn (°C)": min(registro[2] for registro in registros),
        "DTR (°C)": sum(amplitudes) / len(amplitudes),
        "Dias chuvosos (dias)": sum(p >= 1 for p in precipitacoes),
    }
