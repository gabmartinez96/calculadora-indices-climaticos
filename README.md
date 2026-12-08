# Calculadora de índices climáticos

Dashboard em Python para calcular índices climáticos a partir de observações
diárias em CSV.

## Executar

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

No dashboard, envie um arquivo CSV em UTF-8 com as colunas abaixo:

```csv
data,precipitacao_mm,tmin_c,tmax_c
2024-01-01,0,18.2,27.5
2024-01-02,3.4,17.8,25.1
```

As datas devem estar no formato `AAAA-MM-DD`, a precipitação em milímetros e
as temperaturas em graus Celsius. Cada linha deve representar um dia; datas
duplicadas, valores não numéricos, precipitação negativa e `Tmin` maior que
`Tmax` são rejeitados.

## Índices calculados

- **PRCPTOT**: precipitação acumulada nos dias com pelo menos 1 mm.
- **RX1day**: maior precipitação diária.
- **CDD / CWD**: maior sequência consecutiva de dias secos (`< 1 mm`) e
  chuvosos (`>= 1 mm`); datas ausentes interrompem a sequência.
- **TXx / TNn**: maior temperatura máxima e menor temperatura mínima diária.
- **DTR**: média da diferença diária entre temperatura máxima e mínima.
- **Dias chuvosos**: número de dias com pelo menos 1 mm de precipitação.

Execute os testes com `python -m unittest discover -s tests`.
