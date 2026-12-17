import pandas as pd

def detectar_anomalias(dados):
    dados = dados.copy()
    q1 = dados['valor'].quantile(0.25)
    q3 = dados['valor'].quantile(0.75)
    iqr = q3 - q1
    limite = q3 + 1.5 * iqr
    dados['anomalia'] = dados['valor'] > limite
    return dados, limite

if __name__ == '__main__':
    dados = pd.read_csv('transacoes.csv')
    resultado, limite = detectar_anomalias(dados)
    print(f'Limite superior: R$ {limite:.2f}')
    print(resultado.to_string(index=False))
    resultado.to_csv('resultado.csv', index=False)
