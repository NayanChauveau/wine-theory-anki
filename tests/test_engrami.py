"""The Engrami output carries the exact identity of the Anki packages (history is kept)."""

from pathlib import Path
from typing import Any, cast

import pytest

from wset3_anki.build import load_models, prepare
from wset3_anki.engrami import ROOTS, compiled_deck
from wset3_anki.ids import ROOT_DECK_IDS
from wset3_anki.load import load_cards
from wset3_anki.paths import cards_dir, templates_dir

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("edition", ["en", "fr"])
def test_same_identity_as_the_package(edition):
    templates = templates_dir(ROOT)
    result = prepare(load_cards(cards_dir(ROOT)), edition, templates=templates)
    deck = cast(dict[str, Any], compiled_deck(result, edition, templates=templates, version="test"))
    assert [n["guid"] for n in deck["notes"]] == [n.guid for n in result.notes]
    models = load_models(templates)
    for notetype in deck["notetypes"]:
        model = models[notetype["id"]]
        assert (notetype["anki_id"], notetype["name"]) == (model.model_id, model.name)
        assert notetype["fields"] == [f["name"] for f in model.fields]
    assert deck["deck"]["name"] == ROOTS[edition]
    assert deck["deck"]["anki_id"] == ROOT_DECK_IDS[ROOTS[edition]]
    check = pytest.importorskip("engrami.format", reason="engrami library (dev extra)")
    assert check.check_deck(deck) == []
