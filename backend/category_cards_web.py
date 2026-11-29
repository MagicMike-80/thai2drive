"""Add approved learning cards to the existing category carousel."""
from pathlib import Path


def install(html: str) -> str:
    root = Path(__file__).parent / "public_assets" / "category-carousel"
    for anchor in ("</style>", "(async function init() {"):
        if html.count(anchor) != 1:
            raise ValueError("category_cards_web: expected one shell anchor: " + anchor)
    css = (root / "cards.css").read_text(encoding="utf-8")
    script = (root / "cards.js").read_text(encoding="utf-8")
    html = html.replace("</style>", css + "\n</style>", 1)
    return html.replace("(async function init() {", script + "\n(async function init() {", 1)
