import json
import os
import time
from deep_translator import GoogleTranslator

translator = GoogleTranslator(source='auto', target='pt')
SEPARADOR = "|||"
TAMANHO_BLOCO = 15
PAUSA = 1.5

arquivos = [
    "Actors.json",
    "Classes.json",
    "Skills.json",
    "Items.json",
    "Weapons.json",
    "Armors.json",
    "States.json"
]

def traduzir_arquivo(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        data = json.load(f)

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

    coletar(data)

    for i in range(0, len(textos), TAMANHO_BLOCO):
        bloco = textos[i:i+TAMANHO_BLOCO]
        print(f"  Bloco {i//TAMANHO_BLOCO + 1}")
        try:
            traduzido = translator.translate(SEPARADOR.join(bloco))
            partes = traduzido.split(SEPARADOR)
            if len(partes) == len(bloco):
                for (ref, key), novo in zip(refs[i:i+TAMANHO_BLOCO], partes):
                    ref[key] = novo
        except:
            pass
        time.sleep(PAUSA)

    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

for nome in arquivos:
    caminho = os.path.join("data", nome)
    if not os.path.exists(caminho):
        continue

    print(f"Traduzindo {nome}...")
    traduzir_arquivo(caminho)

print("✅ Banco de dados traduzido com sucesso!")
