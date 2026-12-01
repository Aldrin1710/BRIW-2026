"""
Carga el corpus académico en JSON e indexa todos los documentos en Apache Solr.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

SOLR_URL_DEFAULT = "http://localhost:8983/solr/briw"
CORPUS_DEFAULT = Path(__file__).resolve().parent / "corpus_academico.json"


def indexar_en_solr(documentos: list[dict[str, Any]], solr_url: str = SOLR_URL_DEFAULT) -> dict[str, Any]:
    if not documentos:
        return {"indexados": 0}

    ahora = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lote = []
    for doc in documentos:
        copia = dict(doc)
        copia.setdefault("fecha_indexado", ahora)
        copia.setdefault("profundidad", 0)
        copia.setdefault("categorias", [copia.get("categoria", "General")])
        lote.append(copia)

    resp = requests.post(
        f"{solr_url}/update",
        params={"commit": "true"},
        json=lote,
        timeout=30,
    )
    resp.raise_for_status()

    requests.get(
        f"{solr_url}/suggest",
        params={"suggest.build": "true", "wt": "json"},
        timeout=20,
    )
    return {
        "indexados": len(lote),
        "solr_status": resp.json().get("responseHeader", {}).get("status", 0),
    }


def cargar_corpus(
    ruta_corpus: Path = CORPUS_DEFAULT,
    solr_url: str = SOLR_URL_DEFAULT,
    limpiar_antes: bool = False,
) -> dict[str, Any]:
    if limpiar_antes:
        resp = requests.post(
            f"{solr_url}/update",
            params={"commit": "true"},
            json={"delete": {"query": "*:*"}},
            timeout=20,
        )
        resp.raise_for_status()

    documentos = json.loads(ruta_corpus.read_text(encoding="utf-8"))
    return indexar_en_solr(documentos, solr_url=solr_url)


def main() -> None:
    parser = argparse.ArgumentParser(description="Carga e indexa el corpus JSON en Apache Solr")
    parser.add_argument("--corpus", default=str(CORPUS_DEFAULT), help="Ruta al archivo JSON del corpus")
    parser.add_argument("--solr", default=SOLR_URL_DEFAULT, help="URL base del core de Solr")
    parser.add_argument("--limpiar", action="store_true", help="Vaciar el índice antes de cargar")
    args = parser.parse_args()

    res = cargar_corpus(Path(args.corpus), solr_url=args.solr, limpiar_antes=args.limpiar)
    print(f"Corpus indexado en Solr: {res}")


if __name__ == "__main__":
    main()
