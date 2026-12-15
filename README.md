# teodorneagu.ro

Site static, fără bază de date. Paginile se scriu în `src/`, iar `python3 build.py` generează site-ul gata de publicat în `public/`.

- `src/pages/` — conținutul fiecărei pagini; sus stau titlul, descrierea și adresa paginii
- `src/partials/` — antetul, subsolul și secțiunea de newsletter, comune tuturor paginilor
- `src/static/` — stilul, scriptul, fonturile, favicon, `robots.txt`, `_headers`

## Cloudflare Pages

- Framework: niciunul
- Comandă de build: niciuna
- Director de ieșire: `public`

## Înainte de lansare

1. Textele dintre paranteze drepte, marcate cu clasa `tbd`, se înlocuiesc cu textele reale.
2. Formularele (`data-pending`) se leagă de serviciul de e-mail ales.
3. În `build.py`: `PRELAUNCH = False`, apoi `python3 build.py`.

Fonturile (Cormorant Garamond, Inter) sunt găzduite local, sub licența SIL Open Font License 1.1; licențele sunt în `src/static/assets/fonts/`.
