import json
import time
from deep_translator import GoogleTranslator

translator = GoogleTranslator(source='auto', target='pt')
SEPARADOR = "|||"
TAMANHO_BLOCO = 15
PAUSA = 1.5

with open("data/System.json", "r", encoding="utf-8") as f:
    system = json.load(f)

refs = []
textos = []

def coletar(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, str) and v.strip():
                refs.append((obj, k))
                textos.append(v)
            else:
                coletar(v)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, str) and v.strip():
                refs.append((obj, i))
                textos.append(v)
            else:
                coletar(v)

coletar(system)

for i in range(0, len(textos), TAMANHO_BLOCO):
    bloco = textos[i:i+TAMANHO_BLOCO]
    print(f"Traduzindo bloco {i//TAMANHO_BLOCO + 1}...")
    try:
        traduzido = translator.translate(SEPARADOR.join(bloco))
        partes = traduzido.split(SEPARADOR)
        if len(partes) == len(bloco):
            for (ref, key), novo in zip(refs[i:i+TAMANHO_BLOCO], partes):
                ref[key] = novo
    except:
        pass
    time.sleep(PAUSA)

with open("data/System.json", "w", encoding="utf-8") as f:
    json.dump(system, f, ensure_ascii=False, indent=2)

print("✅ System.json traduzido com sucesso (sem travar)!")
