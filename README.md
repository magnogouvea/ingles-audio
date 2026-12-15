# Inglês com áudio

App para estudar inglês com textos e áudio (ouvir, ler e repetir), feito a partir das aulas da Fluency Academy.

**App:** https://magnogouvea.github.io/ingles-audio/

## Como funciona

- `aulas.json` tem os textos de todas as aulas: personagem, frase em inglês e tradução, além do vocabulário.
- Quando você salva uma mudança no `main`, a GitHub Action **Gerar áudios e publicar**:
  1. gera um MP3 para cada frase e palavra nova com vozes neurais ([edge-tts](https://github.com/rany2/edge-tts));
  2. salva os MP3 na pasta `audio/` (os já gerados não são refeitos);
  3. publica o app no GitHub Pages.

O processo leva uns 2 minutos. Acompanhe na aba **Actions**.

## Adicionar uma aula

Edite `aulas.json` no próprio GitHub (ícone de lápis) e acrescente um bloco no fim da lista:

```json
,
{
  "id": "aula-02",
  "titulo": "Aula 2 – Nome da aula",
  "vozes": { "Ana": "en-US-AvaNeural", "Paulo": "en-US-AndrewNeural" },
  "linhas": [
    ["Ana", "Frase em inglês.", "Tradução."],
    ["Paulo", "Outra frase.", "Outra tradução."]
  ],
  "vocabulario": [
    ["word", "palavra"]
  ]
}
```

- `id` precisa ser único.
- `vozes` é opcional. Sem ele, o primeiro personagem fica com voz feminina e o segundo com masculina.
- Outras vozes boas: `en-US-JennyNeural`, `en-US-EmmaNeural`, `en-US-GuyNeural`, `en-US-BrianNeural`, `en-GB-SoniaNeural`, `en-GB-RyanNeural`.

## Aviso

O edge-tts usa o serviço de voz do navegador Microsoft Edge, que não é uma API oficial. Se um dia parar de funcionar, os áudios já gerados continuam no repositório; só as aulas novas precisariam de outro gerador.
