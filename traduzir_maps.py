import os
import json
from deep_translator import GoogleTranslator

translator = GoogleTranslator(source='auto', target='pt')
DATA_DIR = "data"
SEPARADOR = "|||"

def parece_portugues(t):
    if not isinstance(t, str):
        return True
    palavras = [" que ", " não ", " para ", " você ", " com ", " é "]
    t = t.lower()
    return any(p in t for p in palavras)

def traduzir_bloco(textos):
    if not textos:
        return []
    bloco = SEPARADOR.join(textos)
    try:
        traduzido = translator.translate(bloco)
        partes = traduzido.split(SEPARADOR)
        if len(partes) == len(textos):
            return partes
    except:
        pass
    return textos

for arquivo in sorted(os.listdir(DATA_DIR)):
    if not arquivo.startswith("Map") or not arquivo.endswith(".json"):
        continue

    caminho = os.path.join(DATA_DIR, arquivo)
    print(f"Processando {arquivo}...")

    with open(caminho, "r", encoding="utf-8") as f:
        mapa = json.load(f)

    # 🔒 Ignorar arquivos que não são mapas válidos
    if not isinstance(mapa, dict):
        print(f"  Ignorado (formato inválido)")
        continue

    eventos = mapa.get("events")
    if not isinstance(eventos, list):
        print(f"  Ignorado (sem eventos)")
        continue

    textos = []
    refs = []

    for evento in eventos:
        if not isinstance(evento, dict):
            continue
        for pagina in evento.get("pages", []):
            for comando in pagina.get("list", []):
                if comando.get("code") == 401:
                    txt = comando["parameters"][0]
                    if isinstance(txt, str) and txt.strip() and not parece_portugues(txt):
                        refs.append((comando["parameters"], 0))
                        textos.append(txt)

                elif comando.get("code") == 102:
                    for i, op in enumerate(comando["parameters"][0]):
                        if isinstance(op, str) and op.strip() and not parece_portugues(op):
                            refs.append((comando["parameters"][0], i))
                            textos.append(op)

    traduzidos = traduzir_bloco(textos)

    for (ref, idx), novo in zip(refs, traduzidos):
        ref[idx] = novo

    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(mapa, f, ensure_ascii=False, indent=2)

print("✅ Tradução rápida de mapas concluída com sucesso!")
