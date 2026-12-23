import ast
from pathlib import Path

FICHIER = Path(__file__).resolve().parent.parent / "epel_tts.py"


def test_aucune_cle_en_double():
    doublons = []
    for noeud in ast.walk(ast.parse(FICHIER.read_text(encoding="utf-8"))):
        if isinstance(noeud, ast.Dict):
            vues = {}
            for cle in noeud.keys:
                if isinstance(cle, ast.Constant):
                    if cle.value in vues:
                        doublons.append((cle.value, vues[cle.value], cle.lineno))
                    else:
                        vues[cle.value] = cle.lineno
    assert not doublons, f"Clés en double : {doublons}"
