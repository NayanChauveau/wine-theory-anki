"""Write the deck in the Engrami format (`engrami/1`), from the same build as the Anki packages.

The notes, their GUIDs, the notetypes (ids, names, fields, templates, CSS) and the deck tree
come from `build.py` unchanged: a learner who installed an `.apkg` keeps every card and its
review history when the Engrami add-on takes the deck over (it recognizes the notes by GUID
and the notetypes by their Anki id).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

import genanki

from wset3_anki.build import BuildResult, fill_fields, load_models
from wset3_anki.ids import ROOT_DECK_IDS, ROOT_DECK_NAME_EN, ROOT_DECK_NAME_FR
from wset3_anki.render import load_ui

Edition = Literal["en", "fr"]

DECK_ID = "wset3-wine"
HOMEPAGE = "https://github.com/NayanChauveau/wine-theory-anki"
LICENSE = "CC-BY-SA-4.0"
ICON = "🍷"
ROOTS: dict[Edition, str] = {"en": ROOT_DECK_NAME_EN, "fr": ROOT_DECK_NAME_FR}
DESCRIPTIONS: dict[Edition, str] = {
    "en": "Advanced wine study around the WSET Level 3 Award in Wines: regions, grapes, "
    "winemaking, viticulture and tasting.",
    "fr": "Théorie du vin autour du WSET niveau 3 : régions, cépages, vinification, "
    "viticulture et dégustation.",
}


def _notetype(slug: str, model: genanki.Model) -> dict[str, object]:
    return {
        "id": slug,
        "anki_id": model.model_id,
        "name": model.name,
        "kind": "cloze" if model.model_type == genanki.Model.CLOZE else "standard",
        "fields": [f["name"] for f in model.fields],
        "templates": [
            {"name": t["name"], "front": t["qfmt"], "back": t["afmt"]} for t in model.templates
        ],
        "css": model.css,
    }


def _relative(deck: str, root: str) -> str:
    """Deck path under the root deck, as the format expects (`""` is the root itself)."""
    if deck == root:
        return ""
    if not deck.startswith(root + "::"):
        raise ValueError(f"note deck {deck!r} is outside {root!r}")
    return deck[len(root) + 2 :]


def compiled_deck(
    result: BuildResult, edition: Edition, *, templates: Path, version: str
) -> dict[str, object]:
    models = load_models(templates)
    ui_en, ui_fr = load_ui(templates, "en"), load_ui(templates, "fr")
    for note in result.notes:
        fill_fields(note, ui_en=ui_en, ui_fr=ui_fr, bilingual=False)
    root = ROOTS[edition]
    used = sorted({note.model for note in result.notes})
    notes: list[dict[str, object]] = []
    for note in result.notes:
        names = [f["name"] for f in models[note.model].fields]
        notes.append(
            {
                "guid": note.guid,
                "notetype": note.model,
                "deck": _relative(note.deck, root),
                "fields": dict(zip(names, note.fields, strict=True)),
                "tags": list(note.tags),
            }
        )
    return {
        "format": "engrami/1",
        "deck": {
            "id": DECK_ID,
            "edition": edition,
            "name": root,
            "description": DESCRIPTIONS[edition],
            "language": [edition],
            "icon": ICON,
            "homepage": HOMEPAGE,
            "license": LICENSE,
            "version": version,
            "generator": "wset3-anki",
            "anki_id": ROOT_DECK_IDS[root],
        },
        "notetypes": [_notetype(slug, models[slug]) for slug in used],
        "notes": notes,
        "media": [],
    }


def write_engrami(
    result: BuildResult, edition: Edition, *, templates: Path, out_dir: Path, version: str
) -> Path:
    """Write `<out_dir>/<edition>/deck.json` and return its path."""
    deck = compiled_deck(result, edition, templates=templates, version=version)
    path = out_dir / edition / "deck.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(deck, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return path
