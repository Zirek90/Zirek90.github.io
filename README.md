# Mbunnik

Studio site for Mbunnik's Android apps and games, served by GitHub Pages.

- `index.html`: home page, one `<article class="app">` card per app.
- `<app>/privacy/`: each app's privacy policy (the address given in Play Console).
- `mpn-log/privacy/` is generated from `pv-app/docs/privacy-policy.md`:
  `python3 -I tools/policy_to_html.py ../pv-app/docs/privacy-policy.md mpn-log/privacy/index.html`
- `saltwake/privacy/` is generated from `policies/saltwake.md`:
  `python3 -I tools/policy_to_html.py policies/saltwake.md saltwake/privacy/index.html saltwake`

No cookies, analytics or external fonts. The only script, `assets/site.js`, runs the light/dark switch (the choice is kept in localStorage) and closes the privacy pages' language menu.
