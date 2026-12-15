# teodorneagu.ro

Site static, fără bază de date. Paginile se scriu în `src/`, iar `python3 build.py` generează site-ul gata de publicat în `public/`.

- `src/pages/` — conținutul fiecărei pagini; sus stau titlul, descrierea și adresa paginii
- `src/partials/` — antetul, subsolul și secțiunea de newsletter, comune tuturor paginilor
- `src/static/` — stilul, scriptul, fonturile, favicon, `robots.txt`, `_headers`

## Cloudflare Pages

- Framework: niciunul
- Comandă de build: niciuna
- Director de ieșire: `public`

## Până la lansare

Site-ul se vede doar la adresa de test din Cloudflare (`*.workers.dev`) și cere motoarelor de căutare să nu-l indexeze. Domeniul teodorneagu.ro e activ în Cloudflare, dar nu e legat de site.

## La lansare (cu 1–2 luni înainte de apariția cărții)

1. Textele dintre paranteze drepte, marcate cu clasa `tbd`, se înlocuiesc cu textele reale.
2. Formularele (`data-pending`) se leagă de serviciul de e-mail ales, cu liste separate pentru cititori și pentru autori.
3. În `build.py`: `PRELAUNCH = False`, apoi `python3 build.py`.
4. În Cloudflare, Worker-ul `teodorneagu`: se adaugă Custom Domains pentru `teodorneagu.ro` și `www.teodorneagu.ro`.

Fonturile (Cormorant Garamond, Inter) sunt găzduite local, sub licența SIL Open Font License 1.1; licențele sunt în `src/static/assets/fonts/`.
