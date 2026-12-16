"""Gera os MP3 de cada frase e palavra de aulas.json e escreve data.json para o app.

Cada áudio recebe um nome baseado em (voz + texto). Se o texto ou a voz mudar,
um áudio novo é gerado; áudios que já existem não são gerados de novo.
"""
import asyncio
import hashlib
import json
import sys
from pathlib import Path

import edge_tts

RAIZ = Path(__file__).resolve().parent.parent
AUDIO = RAIZ / "audio"
VOZES_PADRAO = ["en-US-AvaNeural", "en-US-AndrewNeural"]
VOZ_VOCAB = "en-US-AvaNeural"


def nome_arquivo(voz: str, texto: str) -> str:
    h = hashlib.sha1(f"{voz}|{texto}".encode("utf-8")).hexdigest()[:16]
    return f"audio/{h}.mp3"


async def gerar(voz: str, texto: str, destino: Path) -> None:
    for tentativa in range(4):
        try:
            tmp = destino.with_suffix(".tmp")
            await edge_tts.Communicate(texto, voz).save(str(tmp))
            if tmp.stat().st_size < 1000:
                raise RuntimeError("arquivo de áudio vazio")
            tmp.replace(destino)
            return
        except Exception as e:  # noqa: BLE001
            print(f"  falhou ({e}); tentativa {tentativa + 1}/4", file=sys.stderr)
            await asyncio.sleep(2 * (tentativa + 1))
    raise SystemExit(f"Não consegui gerar o áudio: {texto!r} ({voz})")


async def main() -> None:
    AUDIO.mkdir(exist_ok=True)
    aulas = json.loads((RAIZ / "aulas.json").read_text(encoding="utf-8"))
    saida, novos = [], 0

    async def audio_para(voz: str, texto: str) -> str:
        nonlocal novos
        rel = nome_arquivo(voz, texto)
        destino = RAIZ / rel
        if not destino.exists():
            print(f"Gerando: [{voz}] {texto}")
            await gerar(voz, texto, destino)
            novos += 1
        return rel

    for aula in aulas:
        vozes = dict(aula.get("vozes") or {})
        for quem, *_ in aula["linhas"]:
            if quem not in vozes:
                vozes[quem] = VOZES_PADRAO[len(vozes) % 2]
        linhas = []
        for quem, en, pt in aula["linhas"]:
            linhas.append({"quem": quem, "en": en, "pt": pt, "audio": await audio_para(vozes[quem], en)})
        voc = []
        for en, pt in aula.get("vocabulario", []):
            voc.append({"en": en, "pt": pt, "audio": await audio_para(VOZ_VOCAB, en)})
        saida.append({"id": aula["id"], "titulo": aula["titulo"], "destaque": aula.get("destaque"), "linhas": linhas, "vocabulario": voc})

    (RAIZ / "data.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Pronto: {len(saida)} aula(s), {novos} áudio(s) novo(s).")


if __name__ == "__main__":
    asyncio.run(main())
