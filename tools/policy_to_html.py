"""Turn an app's privacy policy (Markdown, one block per language split by ---) into its page on the site.

Usage: policy_to_html.py <policy.md> <page.html> [app]   (app: a key of APPS, mpn-log when left out)
"""
import html, re, sys

src, out = sys.argv[1], sys.argv[2]
# app: (name, page description, where the policy is written, its languages in order)
APPS = {
    "mpn-log": ("MPN Log", "Privacy policy of MPN Log, an offline treatment diary for people with PV, ET and MF.",
                "pv-app/docs/privacy-policy.md", ["en", "pl", "de", "es"]),
    "saltwake": ("Saltwake", "Privacy policy of Saltwake, an age-of-sail adventure game for Android.",
                 "policies/saltwake.md", ["en", "pl"]),
}
app = sys.argv[3] if len(sys.argv) > 3 else "mpn-log"
name, description, source, codes = APPS[app]
# (code, name, flag in assets/flags/). style.css names pl, de and es for the language menu: keep the two in step.
langs = [("en", "English", "gb"), ("pl", "Polski", "pl"), ("de", "Deutsch", "de"), ("es", "Español", "es")]
langs = [l for l in langs if l[0] in codes]
blocks = open(src, encoding="utf-8").read().split("\n---\n")
assert len(blocks) == len(langs), len(blocks)

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"\1", s)
    s = re.sub(r"([\w.+-]+@[\w-]+\.[\w.]+\w)", r'<a href="mailto:\1">\1</a>', s)
    s = re.sub(r"(https://[^\s<]+)", r'<a href="\1">\1</a>', s)
    return s

sections = []
for (code, _, _), block in zip(langs, blocks):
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
            parts.append(f"<h2>{inline(line[2:])}</h2>")
        elif line.startswith("## "):
            parts.append(f"<h3>{inline(line[3:])}</h3>")
        elif line.startswith("*") and line.endswith("*") and not line.startswith("**"):
            parts.append(f'<p class="updated">{inline(line[1:-1])}</p>')
        else:
            parts.append(f"<p>{inline(line)}</p>")
    flush()
    sections.append(f'<section class="policy" id="{code}" lang="{code}">\n' + "\n".join(parts) + "\n</section>")

flag = lambda f: f'<img src="../../assets/flags/{f}.svg" alt="" width="24" height="16">'
current = "\n".join(f'            <span class="lang-current" data-lang="{c}" lang="{c}">{flag(f)}{n}</span>' for c, n, f in langs)
items = "\n".join(f'            <li><a href="#{c}" lang="{c}" hreflang="{c}">{flag(f)}{n}</a></li>' for c, n, f in langs)
page = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{name} privacy policy</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="../../assets/style.css">
  <script src="../../assets/site.js"></script>
</head>
<body>
  <!-- Generated from {source}. Edit the policy there, then regenerate this page. -->
  <main class="doc">
    <div class="wrap">
      <div class="doc-top">
        <a class="doc-back" href="../../#{app}">← Mbunnik</a>
        <details class="lang-menu">
          <summary aria-label="Language">
{current}
            <svg class="chevron" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>
          </summary>
          <ul>
{items}
          </ul>
        </details>
        <button class="theme-toggle" type="button" hidden aria-label="Switch theme">
          <svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.5 14.5A8.5 8.5 0 1 1 9.5 3.5a7 7 0 0 0 11 11z"/></svg>
          <svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></svg>
        </button>
      </div>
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
