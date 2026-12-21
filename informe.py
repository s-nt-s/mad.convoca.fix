from os import environ
from core.gancio import Gancio
from datetime import date
from urllib.parse import quote
from core.tags import normalize_tag
from collections import defaultdict

G = Gancio(
    environ['GANCIO_HOST'],
    environ['GANCIO_USER'],
    environ['GANCIO_PASS'],
    start=2000,
    show_recurrent=False
)


def tag_link(t: str):
    encoded_tag = quote(t, safe="")
    return f"[{t}](https://mad.convoca.la/tag/{encoded_tag})"


today = date.today()
with open("docs/TAGS.md", "w") as f:
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Último<br/>uso | Tag |\n")
    f.write("|--:|----------------|:----|\n")
    for t in G.get_tags_info().values():
        encoded_tag = quote(t.tag, safe="")
        dt = t.get_end_date().date()
        f.write(f"| {t.count} | {dt.isoformat()} | {tag_link(t.tag)} |\n")


with open("docs/FIX_TAGS.md", "w") as f:
    olds: dict[str, set[str]] = defaultdict(set)
    news: dict[str, set[str]] = defaultdict(set)
    tags: dict[str, int] = {}
    for e in G.events():
        for tag in e.tags:
            nw = normalize_tag(tag)
            if not nw:
                continue
            for t in nw:
                tags[t] = tags.get(t, 0) + 1
                olds[t].add(tag)
                news[tag].add(t)
    tags = dict(sorted(
        tags.items(),
        key=lambda kv: (-kv[1], kv[0])
    ))
    f.write(f"{today:%Y-%m-%d}\n\n")
    f.write("| # | Tag | Sustituye | \n")
    f.write("|--:|:----|-----------|\n")
    for t, c in tags.items():
        old = olds[t]
        row = [
            str(c),
        ]
        if len(old.difference({t, })):
            row.append(t)
            td: list[str] = []
            for o in sorted(old):
                td.append(tag_link(o))
                nw = news.get(o).difference({t, })
                if nw:
                    td[-1] = td[-1] + f"<small>({' - '.join(sorted(nw))})</small>"
            row.append("<br/>".join(td))
        else:
            row.append(tag_link(t))
            row.append(" ")
        line = " | ".join(row)
        f.write(f"| {line} |\n")


today = date.today()
with open("docs/PLACES.md", "w") as f:
    f.write("| # | Place |\n")
    f.write("|--:|:----|\n")
    for p, c in G.places().items():
        f.write(f"| {c} | [{p.name}](https://mad.convoca.la/place/{p.id}) |\n")
