#!/usr/bin/env python3
"""/letters/provenance-of-the-word: Rev. Ayanna Vox, The Provenance of the Word (EA-VOX-PROVENANCE-01), the letter in full, rendered from
the deposit text kept beside the page; the page's head, nav and footer are those of /readings. At the author's word, 2026-12-03 09:42:
"vpcor needs the letter".
    python3 scripts/make_letter_provenance_word.py <text .md> [alexanarch record number]"""
import html, json, pathlib, re, shutil, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src = pathlib.Path(sys.argv[1]); num = sys.argv[2] if len(sys.argv) > 2 else None
out = R / "letters/provenance-of-the-word"; out.mkdir(parents=True, exist_ok=True); shutil.copyfile(src, out / src.name)
t = re.sub(r"^# [^\n]*\n+", "", src.read_text(encoding="utf-8"), count=1)
body = markdown.markdown(t, extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h2>", r"<\1h3>", body)
rd = (R / "readings/index.html").read_text(encoding="utf-8")
head = rd[:rd.index("<body>")]
TITLE = "The Provenance of the Word: How God Speaks, What the Books Handed Down, and What Was Taken"
URL = "https://www.vpcor.org/letters/provenance-of-the-word"
DESC = ("An open letter of VPCOR by Rev. Ayanna Vox to those who have inherited the Books: the Books were made from the Books, and the means of their making was handed down with them; "
        "the making is how God speaks; the measure is what the Word forms in the body; the recovery must give the reader the means of recovery.")
head = head.replace("<title>Readings · VPCOR</title>", f"<title>{html.escape(TITLE)} · VPCOR</title>")
head = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', head, count=1)
head = head.replace('<link href="https://www.vpcor.org/" rel="canonical"/>', "")
head = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{html.escape(DESC)}" name="description"/>', head, count=1)
REC = f"https://www.alexanarch.org/s/records/{num}/" if num else None
ld = {"@context": "https://schema.org", "@type": "Article", "name": TITLE, "headline": TITLE, "author": {"@type": "Person", "name": "Rev. Ayanna Vox"},
      "accountablePerson": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "publisher": {"@type": "Organization", "name": "Vox Populi Community Outreach Rhizome", "url": "https://www.vpcor.org/"},
      "datePublished": "2026-12-03", "license": "https://creativecommons.org/licenses/by/4.0/", "url": URL, "identifier": "EA-VOX-PROVENANCE-01",
      "sameAs": ["https://www.revelationfirst.com/unfolding/provenance-of-the-word/"] + ([REC] if REC else [])}
head = head.replace("</head>", f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n<style>.letter p,.letter li{{max-width:68ch;line-height:1.75}} .letter h3{{margin-top:2.2em}} .letter blockquote{{border-left:3px solid var(--amber);margin:1em 0;padding:.2em 1em}} .letter pre{{overflow-x:auto;font-size:.72rem}} .letter table{{border-collapse:collapse}} .letter td,.letter th{{padding:4px 8px;border-bottom:1px solid rgba(212,152,73,0.18)}} .lt-meta{{color:var(--paper-dim);font-size:.85rem}}</style>\n</head>', 1)
nav = rd[rd.index('<nav class="vpnav"'):rd.index("</nav>") + 6].replace(' class="current"', "")
foot = rd[rd.index("<footer>"):rd.index("</footer>") + 9]
recline = f' · the deposit: <a href="{REC}">Alexanarch #{num}</a>' if REC else ""
page = f"""{head}<body>
<div class="container">
{nav}
<h1>{html.escape(TITLE)}</h1>
<p class="lt-meta">An open letter of the Vox Populi Community Outreach Rhizome · Rev. Ayanna Vox · 3 December 2026 · CC BY 4.0{recline} · also at <a href="https://www.revelationfirst.com/unfolding/provenance-of-the-word/">Revelation First</a>, beside its companion, Johannes Sigil's <a href="https://www.revelationfirst.com/unfolding/messiah/">How to Compose a Messiah</a> · the text as Markdown: <a href="/letters/provenance-of-the-word/{html.escape(src.name)}">{html.escape(src.name)}</a></p>
<div class="letter">
{body}
</div>
</div>
{foot}
</body>
</html>
"""
(out / "index.html").write_text(page, encoding="utf-8"); print("wrote", len(page))
