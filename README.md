# Detecção de Anomalias em Transações com Python

Protótipo educacional elaborado com apoio de IA para estudo de automação e análise de dados no contexto do bootcamp DIO Bradesco.

## Objetivo
Identificar transações de valor atipicamente alto em dados fictícios utilizando o intervalo interquartil (IQR).

## Execução
```bash
pip install -r requirements.txt
python main.py
```

O programa lê transacoes.csv, calcula o limite Q3 + 1,5 × IQR, sinaliza valores superiores e exporta resultado.csv.

## Limitações
Uma anomalia não comprova fraude. O método considera apenas valores altos e não avalia histórico individual, contexto ou outros indicadores. Os resultados exigem validação humana. Não utilizar dados bancários reais neste exemplo.
