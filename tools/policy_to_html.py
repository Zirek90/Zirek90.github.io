"""Turn pv-app/docs/privacy-policy.md (four languages split by ---) into the site's privacy page."""
import html, re, sys

src, out = sys.argv[1], sys.argv[2]
langs = [("en", "English"), ("pl", "Polski"), ("de", "Deutsch"), ("es", "Español")]
blocks = open(src, encoding="utf-8").read().split("\n---\n")
assert len(blocks) == len(langs), len(blocks)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"\1", s)
    s = re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+\w)", r'<a href="mailto:\1">\1</a>', s)
    return s

sections = []
for (code, _), block in zip(langs, blocks):
    parts, items = [], []
    def flush():
        if items:
            parts.append("<ul>\n" + "\n".join(f"  <li>{i}</li>" for i in items) + "\n</ul>")
            items.clear()
    for line in block.strip().splitlines():
        line = line.rstrip()
        if line.startswith("This is the web copy"):
            continue  # note for the repo, not for readers
        if line.startswith("- "):
            items.append(inline(line[2:])); continue
        flush()
        if not line:
            continue
        if line.startswith("# "):
            parts.append(f'<h2 id="{code}">{inline(line[2:])}</h2>')
        elif line.startswith("## "):
            parts.append(f"<h3>{inline(line[3:])}</h3>")
        elif line.startswith("*") and line.endswith("*") and not line.startswith("**"):
            parts.append(f'<p class="updated">{inline(line[1:-1])}</p>')
        else:
            parts.append(f"<p>{inline(line)}</p>")
    flush()
    sections.append(f'<section class="policy" lang="{code}">\n' + "\n".join(parts) + "\n</section>")

nav = "\n".join(f'          <li><a href="#{c}" lang="{c}">{n}</a></li>' for c, n in langs)
page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MPN Log privacy policy</title>
  <meta name="description" content="Privacy policy of MPN Log, an offline treatment diary for people with PV, ET and MF.">
  <link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../../assets/style.css">
</head>
<body>
  <!-- Generated from pv-app/docs/privacy-policy.md. Edit the policy there, then regenerate this page. -->
  <main class="doc">
    <div class="wrap">
      <a class="doc-back" href="../../#mpn-log">← Mbunnik</a>
      <nav aria-label="Language">
        <ul class="langs">
{nav}
        </ul>
      </nav>
{chr(10).join(sections)}
    </div>
  </main>
  <footer class="site-footer">
    <div class="wrap">© 2026 Mbunnik · <a href="mailto:softwaresolution.mg@gmail.com">softwaresolution.mg@gmail.com</a></div>
  </footer>
</body>
</html>
"""
open(out, "w", encoding="utf-8").write(page)
print("ok", sum(s.count("<h3>") for s in sections), "headings")
