# Szabolcs buszmodell — V0.3 checkpoint (2026-12-17)

## Aktuális kiadás

`index.html` egyetlen önálló HTML, a V0.2 menetrendszerkesztővel és térképes diagnosztikai modullal. A régebbi V0.1 és V0.2 állományok változatlanok. A fejlesztési források: `src/editor_v02.html` (V0.2), `src/map_panel.html`, `src/map_engine.js`; a V0.3 ezekből összeállított export. A desktop böngészőben a GTFS ZIP importálható (ZIP32, tárolt vagy DEFLATE); az adatok nem hagyják el a böngészőt.

## Lezárt döntések

- Nyíregyháza központ, teljes vármegye ráhordása; közel azonos költség a cél, nem igazolt eredmény.
- GTFS calendar + calendar_dates aktív nap; busz és vasút; alakzatok, ha rendelkezésre állnak; ellenkező esetben légvonal.
- Diagnosztika: geometriai 400 m-es lefedettség, hosszú követési hézag, rövid követés hosszú hézaggal, közös folyosó sűrű kínálata, becsült lassú szakasz, potenciális átszállások. Küszöbök változtathatók. Népességpont és területi GeoJSON opcionális.
- Kijelölt közös szakasz indulásainak szerkesztése → a kiválasztott GTFS-utak teljes regionális megállási idejének eltolása → újraelemzés. A térképen a korábbi állapot visszaállítható. Téli/nyári összehasonlításhoz az előző analízis pillanatképe menthető a munkamenetben.
- Az online OSM alaptérkép csak HTTPS-oldalon, bekapcsolás után kerül betöltésre; a diagnosztikai térkép offline működik.

## Validálás

- `node --check map_engine.js`: PASS.
- `node test_map.cjs`: PASS (mesterséges GTFS ZIP, calendar kivétel, shapes, érvénytelen dátum, CSV parser, mind az öt problématípus, rács).
- Összeállított HTML: két átment szkript, 51 egyedi ID a végső UI-bővítés előtt, majd teljes mock-DOM teszt: PASS (szimuláció, szakaszkijelölés, kézi szerkesztő, hálózati rávetítés, visszaállítás, összehasonlítás).
- Nem futott át tényleges országos ZIP-pel; a bemutató földrajzi adatok mesterségesek. Nem végeztünk valós böngészős vizuális QA-t.

## Ismert korlátok / következő feladat

- A hivatalos téli és archivált nyári GTFS-fájl még nem áll rendelkezésre. Korábbi letöltési próbálkozás hálózat-hozzáférési hibába, illetve elutasított böngészőletöltésbe ütközött. Nem ismételni azonos úton.
- Időpont-interpoláció nélküli, üres időmezős megállások és frekvenciaalapú utak nem kerülnek teljesen feldolgozásra. ZIP64 esetén kézzel kibontott TXT-k szükségesek. Memóriavédelem: 1,5 M regionális esemény, 1 M shape pont. A regionális határok alapértelmezésben befoglaló téglalapok, nem hiteles vármegyehatárok.
- Átszállás azonos megálló vagy parent_station alapján, az egyedi transfers.txt szabályok és közeli, külön megállók gyalogos kapcsolatának kezelése következő lépés. Sűrű kínálat nem bizonyított túlkínálat, lassúság nem bizonyított torlódás.
- Következő: a valódi GTFS importjának ellenőrzése városi, majd vármegyei szinten; lakott területi és gyalogoshálózati adatok; GPS/AVL, utasszámlálás, járműforduló, kapacitás; útvonal- és szolgáltatási költségoptimalizálás. GitHub repository: szupert/Szabolcs-Buszmodell. Az index.html és a moduláris források feltöltve; a GitHub Pages aktiválása a tulajdonos feladata. A korábbi helyi tesztállományok és a szintetikus ZIP-fixture még nincsenek a repóban.
