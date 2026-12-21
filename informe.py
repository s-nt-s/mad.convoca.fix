from os import environ
from core.gancio import Gancio
from datetime import date
from urllib.parse import quote
from core.tags import normalize_tag

G = Gancio(
    environ['GANCIO_HOST'],
    environ['GANCIO_USER'],
    environ['GANCIO_PASS'],
    start=2000,
    show_recurrent=False
)

today = date.today()
with open("docs/TAGS.md", "w") as f:
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Último<br/>uso | Tag |\n")
    f.write("|--:|----------------|:----|\n")
    for t in G.get_tags_info().values():
        encoded_tag = quote(t.tag, safe="")
        dt = t.get_start_date().date()
        f.write(f"| {t.count} | {dt.isoformat()} | [{t.tag}](https://mad.convoca.la/tag/{encoded_tag}) |\n")


with open("docs/FIX_TAGS.md", "w") as f:
    ori: set[str] = set()
    tags: dict[str, int] = {}
    for e in G.events():
        ori.update(e.tags)
        for t in normalize_tag(*e.tags):
            tags[t] = tags.get(t, 0) + 1
    tags = dict(sorted(
        tags.items(),
        key=lambda kv: (-kv[1], kv[0])
    ))
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Tag |\n")
    f.write("|--:|:----|\n")
    for t, c in tags.items():
        if t in ori:
            encoded_tag = quote(t, safe="")
            f.write(f"| {c} | [{t}](https://mad.convoca.la/tag/{encoded_tag}) |\n")
            continue
        f.write(f"| {c} | {t} |\n")


today = date.today()
with open("docs/PLACES.md", "w") as f:
    f.write("| # | Place |\n")
    f.write("|--:|:----|\n")
    for p, c in G.places().items():
        f.write(f"| {c} | [{p.name}](https://mad.convoca.la/place/{p.id}) |\n")
