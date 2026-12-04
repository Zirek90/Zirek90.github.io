# Mbunnik

Studio site for Mbunnik's Android apps and games, served by GitHub Pages.

- `index.html`: home page, one `<article class="app">` card per app.
- `<app>/privacy/`: each app's privacy policy (the address given in Play Console).
- `mpn-log/privacy/` is generated from `pv-app/docs/privacy-policy.md`:
  `python3 -I tools/policy_to_html.py ../pv-app/docs/privacy-policy.md mpn-log/privacy/index.html`

No cookies, analytics, scripts or external fonts.
