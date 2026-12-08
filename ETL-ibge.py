import pandas as pd
import json
headers = {
    "User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}

lista = []
with open('mn_limpo.json', 'r') as arquivo:
    dd = json.load(arquivo)
def limpar_json(obj):
    if isinstance(obj, dict):
        return {k.strip(): limpar_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [limpar_json(i) for i in obj]
    if isinstance(obj, str):
        return obj.strip()
    return(obj)

dados_limpos = limpar_json(dd)
df = pd.DataFrame(dados_limpos)
df['municipio_nome'] = df['municipio'].apply(lambda m: m.get('nome', 'N/A'))
df['uf']= df['municipio'].apply(
    lambda m: m.get('microrregiao', {}).get('mesorregiao', {}).get('UF', {}).get('sigla')
)
df.to_csv('bairros_sp.csv', index=False, encoding='utf-8-sig')
print(df[['nome', 'municipio_nome', 'uf']])
