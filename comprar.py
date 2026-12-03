import os

from openai import OpenAI

cliente = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

PREGUNTA = (
    "Explícale la normalización de bases de datos a alguien que "
    "no sabe nada del tema. Usa un ejemplo cotidiano."
)


MODELOS = [
    "nvidia/nemotron-3.5-super-vl:free",
    "baidu/ernie-5.5-flash-preview:free",
]

resultados = []

for modelo in MODELOS:
    print(f"Consultando {modelo}...")
    respuesta = cliente.chat.completions.create(
        model=modelo,
        temperature=0,
        messages=[
            {"role": "system", "content": "Respondes en español de Colombia, de forma clara y en máximo un párrafo."},
            {"role": "user", "content": PREGUNTA},
        ],
    )
    texto = respuesta.choices[0].message.content
    tokens = respuesta.usage.total_tokens
    resultados.append((modelo, texto, tokens))

with open("respuestas.md", "w", encoding="utf-8") as archivo:
    archivo.write(f"# Pregunta\n\n{PREGUNTA}\n\n")
    for modelo, texto, tokens in resultados:
        archivo.write(f"## {modelo}\n\n{texto}\n\n*Tokens usados: {tokens}*\n\n")

print("Listo: respuestas guardadas en respuestas.md")