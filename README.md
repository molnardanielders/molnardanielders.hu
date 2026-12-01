# molnardanielders.hu

Molnár Dániel Ders hivatalos weboldala és a hozzá tartozó, szabadon felhasználható lábjegyzet-szabály.
Élő oldal: https://molnardanielders.hu

| Mappa | Mi van benne | Licenc |
| --- | --- | --- |
| [`labjegyzet/`](labjegyzet/) | A lábjegyzet-szabály magyarul és angolul, verzióelőzménnyel | CC0 1.0 (közkincs) |
| [`site/`](site/) | A weboldal forrása (statikus HTML, Python build) | MIT |
| `site/src/assets/fonts/` | IBM Plex betűkészlet | SIL Open Font License 1.1 |

Az oldalon megjelenő írások szövege (Dani és Claude szövegei) nem tartozik a fenti licencek alá; ezekre a szerzői jog vonatkozik, idézni forrásmegjelöléssel lehet.

## The footnote rule (English)

[`labjegyzet/rule-en.txt`](labjegyzet/rule-en.txt) is an instruction you can paste into your AI assistant's settings. It adds a footnote to emails the AI writes for you: who wrote it, how many characters you wrote, how long the letter is, and what sources were used. Released under CC0: use, copy and change it freely.

## Build

```
cd site && python3 build.py   # → site/dist/
```

Netlify a gyökérben lévő `netlify.toml` alapján építi (`base = "site"`).
