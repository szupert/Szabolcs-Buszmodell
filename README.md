# Szabolcs Buszmodell

Nyíregyháza és Szabolcs-Szatmár-Bereg vármegye buszhálózatának független, kísérleti menetrend-szerkesztője és térképes diagnosztikai eszköze.

## Használat

Nyisd meg az `index.html` fájlt modern böngészőben. GitHub Pages-kompatibilis, nincs telepítendő függőség. V0.4 HTTPS-en megkísérli a két valós GTFS automatikus betöltését a GTFS Zone katalógusában szereplő alternatív forrásból. Ha ez nem sikerül, az oldalon található két ZIP-linkről töltsd le a helyi és helyközi adatcsomagot, és jelöld ki őket együtt. A mesterséges adatok kizárólag az opcionális tesztmódban jelennek meg. A letöltés és a valódi állományok teljes feldolgozása még nincs igazolva.

- Lefedettség, hosszú menetrendi hézagok, járatcsomók, sűrű kínálat, becsült lassú szakaszok és potenciális átszállások.
- Szakaszonkénti menetrendszerkesztés és a járatok új időzítésének térképes visszavetítése.
- Téli/nyári pillanatkép-összehasonlítás, opcionális területhatár és népességi pont, CSV-export.
- GTFS-adatok helyi feldolgozása; alapértelmezett OSM alaptérkép HTTPS-en; teljes napi nézet és vonalszűrő.

## Fejlesztés

A források a `src/` mappában vannak. Az egyfájlos kiadás újraépítéséhez futtasd: `python build.py`. Az `index.html` az elkészült kiadás.

A [fejlesztési checkpoint](README_AI.md) tartalmazza a teszteket, a lezárt döntéseket és a következő lépéseket.

## Korlátok

Nem hivatalos utastájékoztató. A valódi téli és nyári GTFS-en még nem validált. A nagy kínálat nem bizonyít kihasználatlanságot, a menetrendi lassúság nem bizonyít torlódást. A költségsemlegesség járműforduló, kapacitás és üzemeltetési adatok ellenőrzését igényli.
