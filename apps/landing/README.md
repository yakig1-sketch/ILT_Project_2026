# ILT System landing page

The entry page of the system, served at `/` by the beta's Caddy (`infra/beta/Caddyfile.beta`) and copied into the
web image (`infra/cloud/ilt.Dockerfile`). Static files only, no build step: `index.html`, `landing.css`,
`landing.js` and the photo `child-writing.jpg` (960 px, about 80 KB). The look follows the ILT Google Site design
(ink #16324f, amber #d97706, sky #0284c7, paper #faf8f4 with a 28 px grid), in plain CSS with no external scripts or fonts.

- **About**: the research summary, in English, Hebrew or Japanese.
- **Login**: one item per role, each opens the real sign-in page:
  Evaluator and Researcher `/cockpit/`, Analyst `/analyst/`, Sys. Admin `/cockpit/admin`, the child's tablet `/tablet/`.
- **Language**: English, Hebrew (right to left) or Japanese, with SVG flags (flag emoji do not show on Windows).
  The choice is kept in the browser (`ilt.landing_language`); Hebrew and English are also passed to the staff
  apps (`ilt.ui_language`). `?lang=he|en|ja` in the address chooses a language too.
- **Sponsors**: Wacom and WonderNet (with their logos in `sponsors/`) each with its website. The list is `SPONSORS` in `landing.js`.
- **Preview ILT Stroke / Replay**: draws the 3-dot continuous stroke of the ILT letter.

After a change to `landing.css` or `landing.js`, raise the `?v=` number where `index.html` loads them, so Cloudflare and browsers fetch the new file.

Try it locally: `python3 -m http.server 5180 --directory apps/landing`, then open http://127.0.0.1:5180/.

**Terms of Use, Privacy Statement and Accessibility Statement** are in `legal/` (English and Hebrew; Japanese readers get the English), linked from the footer. They are drafts for legal review.

**A copy on Google Sites.** `python3 apps/landing/make-embed.py out.html` builds one self-contained HTML file (stylesheet, script, photo and logos inside; links to https://beta.ilt.network, opened in a new tab). Paste its contents into a Google Sites **Embed** block (Embed code), shown as a full-page embed. Run it again and paste again after each change to the page.
