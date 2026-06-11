#!/usr/bin/env python3
"""
Coleta o mapeamento /retornaListaClassePorResiduo para cada resCodigoIbama
de data/residuos.json, gerando data/classes_por_residuo.json.

Uso:
  export SINIR_BASE_URL=https://admin.sinir.gov.br/api
  export SINIR_CPF_CNPJ=...  SINIR_SENHA=...  SINIR_UNIDADE=...
  python scripts/coletar_classes_por_residuo.py

Requer: requests  (pip install requests)
Observacao: sao 895 chamadas. Ha um intervalo entre requisicoes para nao
sobrecarregar o servico. Reexecucoes aproveitam o progresso ja salvo.
"""
import os, json, time, urllib.parse
import requests

BASE = os.environ["SINIR_BASE_URL"].rstrip("/")
CRED = {"cpfCnpj": os.environ["SINIR_CPF_CNPJ"],
        "senha": os.environ["SINIR_SENHA"],
        "unidade": os.environ["SINIR_UNIDADE"]}
OUT = "data/classes_por_residuo.json"
PAUSA_S = 0.3

def autenticar():
    r = requests.post(f"{BASE}/autenticar", json=CRED, timeout=30)
    r.raise_for_status()
    obj = r.json().get("objeto") or {}
    tok = obj.get("token")
    if not tok:
        raise SystemExit(f"Falha ao autenticar: {r.text[:200]}")
    return tok

def main():
    residuos = json.load(open("data/residuos.json", encoding="utf-8"))
    resultado = {}
    if os.path.exists(OUT):
        resultado = json.load(open(OUT, encoding="utf-8"))
    token = autenticar()
    headers = {"Authorization": f"Bearer {token}"}
    total = len(residuos)
    for i, r in enumerate(residuos, 1):
        cod = r["resCodigoIbama"]
        if cod in resultado:
            continue
        enc = urllib.parse.quote(cod, safe="")
        try:
            resp = requests.get(f"{BASE}/retornaListaClassePorResiduo/{enc}",
                                headers=headers, timeout=30)
            if resp.status_code == 401:           # token expirou
                token = autenticar()
                headers = {"Authorization": f"Bearer {token}"}
                resp = requests.get(f"{BASE}/retornaListaClassePorResiduo/{enc}",
                                    headers=headers, timeout=30)
            resp.raise_for_status()
            resultado[cod] = resp.json().get("objetoResposta", [])
        except Exception as e:
            print(f"[{i}/{total}] ERRO em {cod}: {e}")
            resultado[cod] = {"_erro": str(e)}
        if i % 25 == 0:
            json.dump(resultado, open(OUT, "w", encoding="utf-8"),
                      ensure_ascii=False, indent=2)
            print(f"[{i}/{total}] salvo parcial")
        time.sleep(PAUSA_S)
    json.dump(resultado, open(OUT, "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    print(f"Concluido: {len(resultado)} residuos em {OUT}")

if __name__ == "__main__":
    main()
