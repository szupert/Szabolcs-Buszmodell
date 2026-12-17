# Szabolcs buszmodell — V0.4 checkpoint (2026-12-17)

## Aktuális
- Publikus GitHub repó: https://github.com/szupert/Szabolcs-Buszmodell
- Gyökér index.html: V0.4, commit 6cc55964f78a90f87c0fb1875c952ab7514a0ade, blob e3e9a9f33774deb3a758371d09a82da008504454. A visszaolvasás byte-tartalom szerint egyezik.
- Alapértelmezés: teljes vármegye (befoglaló téglalap), teljes szolgáltatási nap, OSM alaptérkép HTTPS-en, valós GTFS automatikus importkísérlet; mesterséges demo csak külön gombbal.
- Két önálló GTFS ZIP feldolgozása, forrásonkénti ID-névtér, vonalkereső és vonalszűrő; csak beérkezett adatokból képzett térképi hálózat. A diagnosztikai rétegek kapcsolhatók, a hálózat alapból látható.
- Alternatív forrás: GTFS Zone / Transitous katalógus. Helyi: https://sites.gtfs.zone/mav-szemelyszallitasi-zrt-nyiregyhaza/ (64 route rekord, 2689 trip, 524 stop); helyközi: https://sites.gtfs.zone/mav-szemelyszallitasi-zrt-helykozi-busz/ (országos). A katalógusban 2026-12-14—2027-03-15 időszak, változhat.
- Build: src/editor_v04.html, src/map_panel.html, src/map_engine.js, build.py. Az összeállítás reprodukálhatósága karakterpontosan ellenőrizve. V0.2 forrás érintetlen.

## Validálás és nyitott feladat
- Két beágyazott JS syntax PASS; GitHub visszaolvasás PASS. Valós ZIP feldolgozása és élő Pages megjelenítés NEM validált.
- Terminál új forrásra DNS-hibát adott; a böngésző megnyitotta a katalógust, a ZIP letöltés alatt a kapcsolat megszakadt. Nem ismételni azonos úton. Korábbi Transitland letöltési engedély elutasítva, ezt nem megkerülni.
- A két forrás ZIP-e nincs a GitHub tárolóban. A webes program közvetlenül a megadott másik forrásokat olvassa; CORS/letöltési hiba esetén mindkét ZIP kézi importja szükséges. A forrás által engedett újraközlési feltételek ellenőrzése előtt nincs állandó adatmásolat.
- Valódi nyári GTFS szükséges. Lefedettség geometriai becslés, nem lakott területi elemzés; vármegyei poligon és népességadat opcionális. Átszállások még nem teljesen összekapcsoltak a külön GTFS-ek között. Túlkapacitás és forgalmi torlódás igazolásához utas/GPS adat kell.
- Következő: a két valódi ZIP megszerzése, első teljes import futtatása, duplikáció és teljesség ellenőrzése, valódi adatszámok rögzítése, county polygon és szezonális adatok. Ezután költségsemleges optimalizáció valós járműfordulókkal.

## V0.3 történeti checkpoint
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
