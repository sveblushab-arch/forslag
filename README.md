# Förslag – SveBlush hemsidebyrå

## Publicera från en schemalagd körning (24 dec 2026, Elliots ja)
- Kan du pusha direkt till main: gör det efter `git fetch` + rebase. Annars: pusha din gren `claude/project-thread-*` och öppna en pull request mot main **när arbetet är klart och kontrollerat** (inte som utkast). `.github/workflows/automerge.yml` slår ihop den och bygger om sajten, normalt inom ett par minuter. Vänta inte på Elliot och be honom inte trycka Merge.
- Utgå alltid från senaste main (`git fetch origin main` + rebase) innan du pushar, annars blir det lätt konflikt i `_verktyg/leads.json`.
- Kontrollera efteråt att PR:en är sammanslagen och att sidan ger 200 innan något mejl skickas. Konflikt: rebasa, lös den med båda sidors ändringar kvar och pusha igen.
- **Påminnelser (24 dec):** när utskicket har skickat påminnelse 1 eller 2, kör `python3 _verktyg/paminnelse.py p1|p2 <datum> <slug> ...` och sedan `python3 _verktyg/leads_valv.py` innan du pushar. Annars står p1/p2 tomma i Obsidian fast mejlen gått.
- Ändra aldrig något i `.github/`: automatiken stoppar en sådan PR och Elliot får avgöra.

Förhandsvisningar av hemsidor till företag. Varje mapp `<slug>/` är en publicerad sida (GitHub Pages, noindex).

## Produktionslinje (för automationen)
1. `_foretag/<slug>/data.json` – all fakta om företaget (följ schemat i `_foretag/wahras-salong/data.json`).
2. `python3 _verktyg/bygg.py <slug>` – bygger `<slug>/index.html` från `_mall/template.html` och tre mejl i `_foretag/<slug>/`.
3. `python3 _verktyg/kontroll.py <slug>` – måste säga GODKÄND innan något publiceras eller mejlas.
4. Teman per bransch: `salong`, `verkstad`, `hantverk`, `stad`, `mat`, `butik` (`_verktyg/teman.py`).
5. Säljarens uppgifter och pris: `_verktyg/saljare.json`.

Mappar som börjar med `_` publiceras inte av GitHub Pages.

## Snabbaste vägen till nya leads (lärdom 2026-11-23)
- Börja alltid med `git fetch && git checkout -B main origin/main` och jämför `git log -1` med senaste commit i status.md – en inaktuell origin-ref gav 23 nov gammal kod (utan variant B och "exkl. moms").
- Verkstäder: MekoPartner (mekopartner.se/hitta-verkstad/<ort>/<firma>/) och MECA (meca.se/hitta-verkstad/<ort>/<firma>) visar e-post, telefon, öppettider och tjänster per verkstad. Google-betyg och antal: kundernas.se/<namn> eller kundernas.se/bilverkstad/<ort>, dackplatsen.se/<ort>/.
- Salonger m.fl.: offentlig e-post finns sällan på hitta.se – sök arbetsgivarens aktuella platsannonser via JobTech: `https://jobsearch.api.jobtechdev.se/search?q=<bolagsnamn>&limit=20` (arbetsgivare, arbetsplatsadress och ansöknings-e-post). Priser, tider och betyg: Bokadirekt-profilen.
- Domän upptagen (Shopify-koll) → webbsök domänen; ingen sida → föreslå variant med ort (t.ex. kamochsaxvallentuna.se).
- **Firecrawl Maps = betygskällan (lärdom 2026-11-30):** `alexandria_library_read` med `{"provider":"firecrawl-maps","capability":"businesses/search","options":{"query":"<namn> <ort>","country":"se","language":"sv"}}` ger Googles snitt + antal, telefon, öppettider och webbplats (null eller kedjesida = ingen egen sida) – 10 per anrop, 10 krediter per sökning. `firecrawl_scrape` läser MECA-/MekoPartner-listor (en sida = alla verkstäder med e-post), allabolag och upptagna domäner som WebFetch blockerar. Gav 14 leads på en morgon 30 nov. Dagliga krediter räcker till ca 60 sökningar – lägg dem på kandidater som redan har offentlig e-post.
- **Uttömda källor (lärdom 2026-11-27):** fyra agenter (ca 145 sökningar, ca 120 kandidater) gav 0 leads. Lägg inga sökningar på: MECA/MekoPartner i Norrland, Värmland, Östergötland, Blekinge, Gotland, Södermanland (nästan alla har egen domän, < 10 omdömen eller är redan använda); Reco/Kundernas för hantverk och städ (nästan alla har egen sida); Bokadirekt-profiler för e-post (visas bara som ikon – e-post finns bara i tjänstetexter). Fristående verkstäder i större orter (Umeå, Sundsvall, Östersund) har nästan alltid egen sida. Prova i stället först: kön i `_verktyg/kandidater.md` ("Nästan klara 27 nov"), jobbsafari-listor per yrke/län (hämtas utan sökning, ca var tionde annons har e-post), Skåne/Halland/Västra Götaland/Mälardalen. I schemalagda körningar besvaras inga WebFetch-behörighetsfrågor → profilsidor och upptagna domäner som inte stått ordagrant i en sökträff går inte att öppna; välj kandidater vars domänkoll blir "ledig" i Shopify-kollen.
- **Betyget först** (lärdom 2026-11-26): Google-betyget är flaskhalsen – en verkstad utan kundernas.se-sida går inte att verifiera från molnet. Sök därför `MECA Bilservice <län/ort>` med `allowed_domains: ["kundernas.se"]` (titeln visar ofta snitt + antal), välj ≥4,0/≥10 utan egen webbplats, och hämta sedan MECA-sidan via en sökträff med `allowed_domains: ["meca.se"]` för e-post. Kolla orten mot senaste 14 dagarna FÖRST. Kandidatkön `_verktyg/kandidater.md` har kvar de som redan har betyg (avsnittet "Nästa körning – betyg finns").
- Sökbudgeten (200) delas av alla agenter i HELA körningen – en andra omgång agenter efter ca 190 sökningar får 0. Fördela: ca 6 agenter × 25 sökningar, och spara ca 20 till huvudpasset (domänkoll, stickprov).
- Sökbudget (lärdom 2026-11-24): WebSearch har 200 sökningar per körning, delat av alla agenter. Börja med MECA:s översiktslista https://www.meca.se/hitta-verkstad – den visar e-post för alla MECA-verkstäder (gmail/hotmail/telia-adress = oftast ingen egen sida) – och sålla där innan du söker. Max 2 parallella agenter.
- Google Maps och Pages-adressen går inte att hämta från molnmiljön – kontrollera publicering med GitHub-connectorn (filer + Actions "pages build and deployment").


- **Domänkoll med sökning (lärdom 2026-12-01):** Shopify-kollen säger bara upptagen/ledig, och Kundernas webbplatsfält + allabolag missar egna sidor (6 av 10 "OK" hade egen sida 1 dec). Kör alltid EN WebSearch med `allowed_domains` = 3–8 troliga domäner (namnet, namnet+ort, e-postens lokala del, .se/.com) innan du bygger – träff = egen sida. 0 träffar på en upptagen namndomän räcker inte; öppna den (Firecrawl).

- **Firecrawl-budget (lärdom 2026-12-02):** dagspotten är ca 100 krediter. Maps kostar ca 10 per sökning, en scrape 1. Fyra parallella agenter med Maps tömde potten på några minuter 2 dec → 0 scrapes. Regel: inga Maps i agenter; huvudpasset gör först kandidatköns "öppna domänen"-scrapes (1 kredit = ofta ett färdigt lead), sedan högst 4 Maps-sökningar, och lämnar ca 30 krediter till 09:41.
- **TLS-fel på en upptagen domän (lärdom 2026-12-03):** använd ALDRIG `skipTlsVerification` i firecrawl_scrape – anropet nekas av behörighetskontrollen i schemalagda körningar och körningen hängde 9 h (0 leads 3 dec). TLS-fel = "går inte att öppna" → skriv i kön, gå vidare. Saknar domänen DNS eller visar 404 "No site here"/registrarens parkering = parkerad.
- **Point S** (ny källa 2026-12-02): point-s.se/hitta-verkstad – 158 fristående däckverkstäder, mallsida med bolagsnamn, adress, telefon, e-post, tider. WebSearch allowed_domains ["point-s.se"] + "@telia.com"/"@gmail.com" + region → WebFetch sökträffarna. adressKalla = "Point S verkstadssida". Webbplatsfält = dackteam.se räknas som kedjesida.
- **Säker Vatten** (rör/VVS): sakervatten.se/company/<id>/<namn>/ visar e-post och hemsida per firma (org.nr syns – skriv aldrig in det). Betyget måste komma från Maps.

- **Utan Maps (lärdom 2026-12-04):** Firecrawl Maps (`alexandria_library_read`) nekas av behörighetskontrollen i schemalagda körningar – använd den inte. Fungerar: AD-verkstadssidor med `firecrawl_scrape` + `onlyMainContent` + `excludeTags: ["img","footer","nav","picture","svg"]` (ca 1k tokens, e-post/tider/tjänster) → en agent hämtar Google-betyg från kundernas.se (ort- och profilsidor) och gör domänsökningen → huvudpasset scrapar namndomänen (DNS-fel = parkerad). Gav 6 av 11 leads 4 dec. Logotyper över ca 21 tecken klipps i mobilmenyn – bygg.py varnar.

## Sista kontroll före utskick (sedan 24 nov)
`python3 _verktyg/sista_kontroll.py <slug> … [--mejl 2|3]` kontrollerar mottagare, företagsnamn, exakt en rätt länk, platshållare, Signatur (`class="bento`), enskild firma och `_verktyg/sparrlista.txt`, och skriver ut to/subject/body som JSON för send_message. Gmail-kontrollerna (tidigare mejl, avsändarnamn, taket) och kontroll.py körs fortfarande separat. Nytt nej → lägg adressen i sparrlista.txt.

## Del B – snabbväg och takräkning (lärdom 2026-12-04)
- Taket är **15 förstamejl per dag** (Elliots order 3 dec, `claude/kallor-och-svagheter.md` går före automation.md:s gamla 30).
- Räkna dagens förstamejl i Gmail med `in:sent after:<idag> subject:"jag har byggt en hemsida åt er"` (view METADATA_ONLY): räkna bara trådar med `messageCount` 1 vars första meddelande är från i dag – påminnelser i gamla trådar har samma ämne och ska inte räknas.
- **En sökning räcker (9 dec):** samma sökning med view `THREAD_VIEW_SUMMARY` ger både `messageCount` och `addressDisplayNames` – takräkning och avsändarkontroll ("Elliot Bergström · SveBlush") i ett anrop. Svar/rättelser i gamla trådar ("Sv: …", messageCount 2+) dyker upp i samma träfflista – räkna dem inte.
- Studsar/Google-varningar: `after:<idag> (from:mailer-daemon OR from:postmaster OR subject:"Delivery Status Notification")` och `after:<idag> from:google.com (begränsat OR limited OR suspended)`.
- **Studsar + Google i en sökning (15 dec):** `after:<idag> (from:mailer-daemon OR from:postmaster OR subject:"Delivery Status Notification" OR (from:google.com (begränsat OR limited OR suspended OR blockerat)))`. Snabbvägen blir då tre anrop: `db_query leads where stage == "Klar att skicka"`, takräkningen ovan och den här sökningen.
- 13:23 med 0 leads i "Klar att skicka" och bara `_verktyg/kandidater.md`/README ändrade sedan Del A (`git show --stat`) → inget kontroll.py/sista_kontroll behövs: logga `runs/<idag>` (klar: true) och avsluta. Hela körningen tar då ca 5 min.

## Källor som fungerar 8 dec (utan Maps, få krediter)
- **Kundernas ortssidor via Firecrawl:** `https://kundernas.se/bilverkstad/<ort>` (1 kredit) visar alla verkstäder i orten med Googles snitt + antal. Profilsidan `kundernas.se/<slug>` visar "Besök hemsidan". Kategorin finns för bilverkstad men är tunn för städ.
- **AD:s regionsidor:** `https://adbildelar.se/butik-verkstad/bilverkstad-<ort>/` listar ca 10 AD-verkstäder i närheten med länk till varje verkstadssida (e-post, tider, tjänster).
- **Reco-listor (gratis):** WebSearch `reco städhjälp <län> omdömen kategori` (allowed_domains reco.se) → WebFetch listan och profilerna (profilen visar webbplats och ofta öppettider). Slug för städ = `städhjälp`.
- **Bolagsform på 1 kredit:** Firecrawl `https://www.allabolag.se/what/<namn>` – AB visar omsättning; "Registrerad verksamhet" med ÅÅMMDD-XXXX = enskild firma (hoppa över).
- **VARNING:** Firecrawls `metadata.robots` och rawHtml innehåller inbäddade iframes (Recos widget har `noindex`). Lita bara på sajtkoll.py (läser sidans egen `<head>` sedan 8 dec).

## AD-regionsidor som finns (lärdom 2026-12-09 – spara krediter)
- Finns: `bilverkstad-vaxjo`, `bilverkstad-jonkoping` (även Värnamo, Skövde/Hjo, Tranås, Anderstorp), `bilverkstad-falun` (Hofors, Ludvika, Rättvik), `bilverkstad-sundsvall` (Sala, Östhammar, Vilhelmina), `bilverkstad-skovde` (Lidköping, Ulricehamn, Stenstorp, Tibro). 404: `bilverkstad-gavle`, `bilverkstad-uppsala`, `bilverkstad-linkoping`. Hämta med `formats: ["links"]` (kort svar).
- Snabbaste vägen till ett AD-lead (ca 5 krediter, 1 WebSearch): AD-verkstadssidan (e-post + tider) → `kundernas.se/bilverkstad/<ort>` (Google-betyg; profilens "Besök hemsidan" = AD-sidan betyder ingen egen sida) → `allabolag.se/what/<namn>` → namndomänen + EN domänsökning med allowed_domains. Svaghet som alltid är sann för dem: konkurrent i orten med fler Google-omdömen + "Kundernas länk till er hemsida går till AD:s lista".
- Google Maps-kandidater (salonger/hantverkare) från Dagens lista: kolla bolagsform, tider och e-post FÖRST – 9 dec föll 16 av 17 på det eller på en modern sajt.

## Källor som gav leads 10 dec (lärdom 2026-12-10)
- **Kundernas AD-profil = snabbaste sorteringen:** "Besök hemsidan" till adbildelar.se eller ingen länk alls = ingen egen sida; till egen domän = Lyft-kandidat (scrapa rawHtml, 1 kredit). 10 dec gav det 2 Lyft med gamla sidor (Söders Bil: ingen viewport + andra tider än AD; Värmlands Bilteknik: FrontPage 4.0, "ingår i MekoPartner", meta-beskrivning från ett byggföretag).
- **Point S-sida + Däckplatsen-profil:** Point S ger e-post och tider, Däckplatsens verkstadsprofil (1 kredit) ger Google-betyg + antal. En namndomän som vidarebefordras till dackteam.se = kedjesida (räknas som parkerad, Ludvika Gummiverkstad).
- **AD-regionsidor som också finns:** bilverkstad-hassleholm, bilverkstad-laholm, bilverkstad-kristianstad (hämta med formats ["links"]).
- **Däckteam-sidor:** visar ofta en standardrad "Stängt 09:00 - 09:20 Samt 12:50 - 13:30" bredvid verkstadens egen lunchtid – det är mallen, inte verkstadens fel.
- WebSearch-agenter på småbutiker/hantverkare med egen sajt ger ~0 (sajterna syns inte i indexet och WebFetch nekas) – ge dem kedjelistor och Kundernas i stället.

## Källor som gav leads 14 dec (städ/fönsterputs, v.51)
- Samma väg som 11 dec (Reco-profiler med tider + egen sajt), 3 agenter med ett geografiskt område var → ca 44 kandidater. Sajtkollen i huvudpasset: Firecrawl markdown (1 kredit), sedan allabolag /what/ (1 kredit) och branding (1 kredit) = ca 3–4 krediter per lead.
- **Jämför alltid sajtens telefonnummer och adress med Reco-profilen** – 5 av 9 leads 14 dec hade en sådan avvikelse. Wix-sajter med `format-detection telephone=no` och nummer som ren text = numret går inte att trycka på.
- allabolag /what/: skriv namnet utan "i"/"AB" om första sökningen ger 0 (All Städ i Malmö → All Städ Malmö).

## Källor som gav leads 11 dec (utan verkstäder – order 10 dec)
- Reco-profiler som visar **öppettider + egen webbplats** är det snabbaste vägen till Lyft-leads i städ, måleri, bygg och VVS. Hitta dem med WebSearch `allowed_domains: ["reco.se"]` på tidsfraser: `"Mån-Fre: 07:00-16:00" målare AB`, `"Mån-Fre: 08:00-17:00" städ AB` osv. (en agent hittade 13–16 profiler på ca 20 sökningar).
- Reco-profilen går att hämta med WebFetch; egna sajter nekas ofta av WebFetch – öppna dem med Firecrawl `formats: ["markdown"]`, `onlyMainContent: false`, `excludeTags: [img, svg, picture, script, style, iframe]` (1 kredit). Bolagsform + omsättning: Firecrawl `allabolag.se/what/<namn>` (1 kredit). Ca 3 krediter per färdigt lead.
- Leta efter: kontaktuppgifter som länkar till startsidan eller `#`, mallrester (Big Title, @wix, #1/#2/#3, {vendor_count}), "Ring oss" med annat nummer, pris på startsidan som inte finns i prislistan, gamla tävlingar/kampanjer, olika tider/adress/nummer på sajten mot Reco/allabolag, motstridig ROT/RUT-text.
- Sajter byggda av webbyrå 2025–2026 (Webflow, nya WordPress) har nästan aldrig brister – hoppa direkt.
