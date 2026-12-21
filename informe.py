from os import environ
from core.gancio import Gancio
from datetime import date
from urllib.parse import quote
from core.tags import normalize_tag, TagAlias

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
        dt = t.get_end_date().date()
        f.write(f"| {t.count} | {dt.isoformat()} | [{t.tag}](https://mad.convoca.la/tag/{encoded_tag}) |\n")


with open("docs/FIX_TAGS.md", "w") as f:
    ori: set[str] = set()
    tags: dict[TagAlias, int] = {}
    for e in G.events():
        ori.update(e.tags)
        for t in normalize_tag(*e.tags):
            tags[t] = tags.get(t.tag, 0) + 1
    tags = dict(sorted(
        tags.items(),
        key=lambda kv: (-kv[1], kv[0].tag)
    ))
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Tag | Sustituye | \n")
    f.write("|--:|:----|-----------|\n")
    for t, c in tags.items():
        row = [
            str(c),
        ]
        if t.hasAlias():
            row.append(t.tag)
            row.append("")
            for a in t.alias:
                encoded_tag = quote(a, safe="")
                row[-1] = row[-1] + f"[{a}](https://mad.convoca.la/tag/{encoded_tag}) "
        else:
            encoded_tag = quote(t.tag, safe="")
            row.append(f"[{t.tag}](https://mad.convoca.la/tag/{encoded_tag})")
            row.append(" ")
        line = " | ".join(row)
        f.write(f"| {line} |\n")


today = date.today()
with open("docs/PLACES.md", "w") as f:
    f.write("| # | Place |\n")
    f.write("|--:|:----|\n")
    for p, c in G.places().items():
        f.write(f"| {c} | [{p.name}](https://mad.convoca.la/place/{p.id}) |\n")
