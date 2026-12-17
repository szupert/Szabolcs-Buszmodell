# Szabolcs Buszmodell

Nyíregyháza és Szabolcs-Szatmár-Bereg vármegye buszhálózatának független, kísérleti menetrend-szerkesztője és térképes diagnosztikai eszköze.

## Használat

Nyisd meg az `index.html` fájlt modern böngészőben. GitHub Pages-kompatibilis, nincs telepítendő függőség. A bemutató adatok mesterségesek; a valódi elemzéshez tölts be hivatalos GTFS ZIP-et vagy külön GTFS TXT-fájlokat.

- Lefedettség, hosszú menetrendi hézagok, járatcsomók, sűrű kínálat, becsült lassú szakaszok és potenciális átszállások.
- Szakaszonkénti menetrendszerkesztés és a járatok új időzítésének térképes visszavetítése.
- Téli/nyári pillanatkép-összehasonlítás, opcionális területhatár és népességi pont, CSV-export.
- GTFS-adatok helyi feldolgozása; opcionális OSM alaptérkép HTTPS-en.

## Fejlesztés

A források a `src/` mappában vannak. Az egyfájlos kiadás újraépítéséhez futtasd: `python build.py`. Az `index.html` az elkészült kiadás.

A [fejlesztési checkpoint](README_AI.md) tartalmazza a teszteket, a lezárt döntéseket és a következő lépéseket.

## Korlátok

Nem hivatalos utastájékoztató. A valódi téli és nyári GTFS-en még nem validált. A nagy kínálat nem bizonyít kihasználatlanságot, a menetrendi lassúság nem bizonyít torlódást. A költségsemlegesség járműforduló, kapacitás és üzemeltetési adatok ellenőrzését igényli.
