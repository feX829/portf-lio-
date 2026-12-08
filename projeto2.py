import json
import requests
headers = {    "User-Agent": "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36",
    "Accept": "application/json",
    "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.8",
}
def limpar_json(obj):
    if isinstance(obj, dict):
        return {k.strip(): limpar_json(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [limpar_json(i) for i in obj]
    if isinstance(obj, str):
        return obj.strip()
    return(obj)


codigo = "3304557"
url = f"https://servicodados.ibge.gov.br/api/v1/localidades/municipios/{codigo}/distritos"
response = requests.get(url, headers=headers)
dd = response.json()
with open("rj.json", "w", encoding="utf-8") as rj:
    json.dump(dd, rj, ensure_ascii=False)

print(dd)
    
