import sys
import json
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
)

def corrigir_texto(texto):
    prompt = f"Para erros de escrita e gramatical, Corrija o texto em português do Brasil, porém não crie pontuação, não inclua virgulas e não coloque em caixa alta letras: '{texto}'"
    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt,
        store=False,
    )
    texto_corrigido = response.output_text.strip()
    # Remove prefixo padrão se existir
    idx1 = texto_corrigido.find('\"')
    if idx1 != -1:
        texto_corrigido = texto_corrigido[idx1+1:]
        idx2 = texto_corrigido.find('\"')
        if idx2 != -1:
            texto_corrigido = texto_corrigido[:idx2]
    return texto_corrigido

def main():
    if len(sys.argv) < 2:
        texto = "texto informado errado"
    else:
        texto = sys.argv[1]
    print(f"Texto original: {texto}")
    texto_corrigido = corrigir_texto(texto)
    print(f"Texto corrigido: {texto_corrigido}")
    if texto_corrigido == texto:
        print(json.dumps({"1": ""}, ensure_ascii=False))
    else:
        print(json.dumps({"0": texto_corrigido}, ensure_ascii=False))


if __name__ == "__main__":
    main()