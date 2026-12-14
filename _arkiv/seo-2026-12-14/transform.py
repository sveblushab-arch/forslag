import json,re,html,sys
arts={a['handle']:a for a in json.load(open('/home/claude/seo/articles.json'))}
UPD='<p><em>Uppdaterad 14 december 2026.</em></p>'
C={
'vad-kostar-en-hemsida-for-foretag':dict(
 seo='Vad kostar en hemsida för företag? Prisexempel 2026',
 ans='Kort svar: En enkel hemsida för ett litet företag kostar oftast 5 000–15 000 kr att bygga enligt Offertas prisguide, plus domän (cirka 100–200 kr per år) och drift. Bygger du själv i Wix eller Squarespace betalar du en månadsavgift och lägger din egen tid. Webbutik och specialfunktioner kostar 20 000–100 000 kr eller mer.',
 hubs=[('/pages/webbshop-foretag','<p>Ska du sälja varor på nätet? Läs vad en <a href="/pages/webbshop-foretag">webbshop för butik</a> kostar och vad som ingår.</p>'),
       ('href="/pages/hemsidor">hemsida för företag<','<p>Vill du se vad som ingår i en färdig <a href="/pages/hemsidor">hemsida för företag</a>, med pris och exempel? Där finns allt på en sida.</p>')],
 faq=[('Vad kostar en enkel hemsida för ett litet företag?','Enligt Offertas prisguide kostar en enkel sida ungefär 5 000–15 000 kr och en mellanstor hemsida med anpassade funktioner 20 000–50 000 kr. Till det kommer domän och drift.'),
      ('Vad kostar en hemsida per år?','Domänen kostar i genomsnitt 100–200 kr per år enligt Shopify. Drift och ändringar kostar olika mycket hos olika leverantörer, så fråga exakt vad som ingår i månadsavgiften.'),
      ('Är det billigare att göra hemsidan själv?','Abonnemanget i Wix eller Squarespace kostar från ungefär 16–29 dollar i månaden enligt Tech Insider 2026. Den stora kostnaden är din egen tid för texter, bilder, mobilversion och synlighet på Google.'),
      ('Ska priset vara med eller utan moms?','Byråer anger ofta priser exkl. moms till företag. Fråga alltid, eftersom 25 procent moms gör stor skillnad: 4 900 kr exkl. moms blir 6 125 kr inkl. moms.'),
      ('Vad kostar en hemsida hos SveBlush?','4 900 kr en gång och 249 kr i månaden, båda exkl. moms. Du ser sidan färdig innan du betalar, och betalar först när du är nöjd.')]),
'behover-foretaget-en-hemsida-om-jag-har-facebook':dict(
 seo='Behöver mitt företag en hemsida om jag har Facebook?',
 ans='Kort svar: Ja. De flesta småföretag behöver en egen hemsida även med Facebook och Instagram. På sociala medier äger du inte kontot, inlägg försvinner i flödet och alla kunder har inte konto. Hemsidan är stället där tjänster, priser, öppettider och telefon alltid finns, och den Google kan visa när någon söker på ditt namn.',
 hubs=[('/blogs/hemsidetips/google-foretagsprofil-skapa-gratis','<p>Ett gratis första steg är att skapa en <a href="/blogs/hemsidetips/google-foretagsprofil-skapa-gratis">Google företagsprofil</a>, så att du syns på kartan, och länka den till hemsidan.</p>'),
       ('href="/pages/hemsidor">hemsida för företag<','<p>Vill du se hur en enkel <a href="/pages/hemsidor">hemsida för företag</a> kan se ut och vad den kostar? Allt finns på en sida.</p>')],
 faq=[('Räcker det med en Facebooksida för ett litet företag?','För de flesta inte. Facebook är bra för att visa vardagen, men priser, öppettider och kontakt sprids ut i inlägg och alla kunder har inte konto. En egen hemsida samlar allt på ett ställe.'),
      ('Vad händer om mitt Facebook- eller Instagramkonto stängs?','Då försvinner sidan och det du byggt upp där. Myndigheten SBDC i Västra Australien rådde 2025 småföretag att ha en egen webbplats och en egen kundlista just därför.'),
      ('När räcker det med bara sociala medier?','När du precis har startat och testar idén, när alla kunder kommer via rekommendationer och du redan har fullt, eller när du bara säljer via en marknadsplats. Skaffa ändå domänen i ditt namn.'),
      ('Vad ska finnas på en enkel företagshemsida?','Vad du gör och var, tjänster och priser, öppettider, ett telefonnummer som går att trycka på, adress eller område, länk till bokning och några riktiga bilder från verksamheten.'),
      ('Vad kostar en enkel hemsida?','Enligt Offertas prisguide ungefär 5 000–15 000 kr för en enkel sida via byrå, plus domän och drift. Hela genomgången finns i artikeln om vad en hemsida kostar.')]),
'hemsida-for-bilverkstad':dict(
 title='Hemsida för bilverkstad: det här ska finnas med',
 seo='Hemsida för bilverkstad: checklista med 7 punkter',
 ans='Kort svar: En hemsida för bilverkstad ska på några sekunder visa vad ni gör, var ni ligger, när ni har öppet, hur kunden bokar och ungefär vad det kostar. Telefon och boka-knapp ska ligga överst i mobilen. Kunden har ofta en varningslampa som lyser och vill ringa i dag, inte läsa om er historia.',
 hubs=[('/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag','<p>Funderar du på budgeten? Läs <a href="/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag">vad en hemsida kostar för företag</a>, med prisexempel och frågor att ställa.</p>')],
 faq=[]),
'google-foretagsprofil-skapa-gratis':dict(
 title='Google företagsprofil: så skapar du den gratis',
 seo='Google företagsprofil: så skapar du den gratis 2026',
 ans='Kort svar: Google företagsprofil är gratis. Du skapar den på business.google.com med ett Google-konto, fyller i namn, kategori, kontaktuppgifter och område, och verifierar sedan att du äger företaget, till exempel via telefon, e-post eller ett kort videoklipp. Ifyllandet går snabbt, men verifieringen kan ta upp till några arbetsdagar.',
 hubs=[('href="/pages/hemsidor">hemsida för företag<','<p>Profilen fungerar bäst ihop med en egen <a href="/pages/hemsidor">hemsida för företag</a> som profilen kan länka till.</p>'),
       ('/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag','<p>Undrar du vad en sådan sida kostar? Läs <a href="/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag">vad en hemsida kostar för företag</a>.</p>')],
 faq=[('Hur verifierar jag min Google företagsprofil?','Google väljer vilka sätt som finns för just ditt företag, till exempel en kod via telefon eller e-post, eller ett kort videoklipp som visar att företaget finns och att du får hantera det. Verifieringen kan ta upp till några arbetsdagar.')]),
'hemsida-for-dackverkstad':dict(
 title='Hemsida för däckverkstad: det här ska finnas med',
 seo='Hemsida för däckverkstad: checklista inför däckbytet',
 ans='Kort svar: En hemsida för däckverkstad ska få kunden att boka eller ringa inom en minut. Visa däcktjänsterna, vad ett hjulbyte kostar, om ni har däckhotell, öppettider under säsong och en boka-knapp överst i mobilen. De flesta byter däck samma veckor som alla andra och väljer verkstaden som svarar tydligast.',
 hubs=[('/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag','<p>Funderar du på budgeten? Läs <a href="/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag">vad en hemsida kostar för företag</a>.</p>'),
       ('/blogs/hemsidetips/ar-min-hemsida-mobilanpassad','<p>De flesta letar däckverkstad i telefonen. Kolla om <a href="/blogs/hemsidetips/ar-min-hemsida-mobilanpassad">er hemsida är mobilanpassad</a> på två minuter.</p>')],
 faq=[]),
'ar-min-hemsida-mobilanpassad':dict(
 seo='Är min hemsida mobilanpassad? Så testar du gratis',
 ans='Kort svar: Din hemsida är mobilanpassad om den går att läsa och använda i telefonen utan att du zoomar, scrollar i sidled eller letar efter knappar. Öppna sidan i din egen mobil och gå igenom checklistan nedan, och kör sedan ett gratis hastighetstest. Googles gamla mobilvänlighetstest finns inte längre.',
 hubs=[('href="/pages/hemsidor">','<p>Klarade sidan inte testet? Se hur en <a href="/pages/hemsidor">mobilanpassad hemsida för företag</a> byggs hos oss.</p>'),
       ('/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag','<p>Vill du veta vad en ny sida kostar? Läs <a href="/blogs/hemsidetips/vad-kostar-en-hemsida-for-foretag">vad en hemsida kostar för företag</a>.</p>')],
 faq=[]),
'webbshop-for-butik-mdcards-gavle':dict(
 seo='Webbshop för butik: 4 saker som behövs, exempel Gävle',
 ans='Kort svar: En webbshop för en lokal butik behöver fyra saker: ett lager som stämmer med hyllan, hämta i butiken i kassan, betalsätt som kunderna redan använder och villkor som följer reglerna för distansköp. Här går vi igenom alla fyra med exemplet mdcards.se, en Pokémonbutik i Gävle som gick live den 14 december 2026.',
 hubs=[('Checklista: webbshop för butik','<h2>Checklista: webbshop för butik</h2>\n<table><thead><tr><th>Det här</th><th>Varför</th></tr></thead><tbody><tr><td>Lager som stämmer med hyllan</td><td>Kunden ska inte kunna köpa något som redan är sålt.</td></tr><tr><td>Hämta i butiken</td><td>Kunden betalar online och hämtar själv, utan frakt.</td></tr><tr><td>Betalsätt kunderna redan använder</td><td>Färre steg i kassan.</td></tr><tr><td>Köpvillkor, retur, leverans och kontakt</td><td>Krävs vid distansköp.</td></tr></tbody></table>'),('/pages/hemsidor','<p>Behöver du ingen webbshop utan bara en sida som visar vad du säljer? Läs om vår <a href="/pages/hemsidor">hemsida för företag</a>.</p>')],
 faq=[('Gäller ångerrätten om kunden hämtar i butiken?','Ja, normalt. Enligt Konsumentverket har kunden ångerrätt när köpet görs i webbshoppen, även om varan hämtas eller betalas i butiken. Reserverar kunden bara varan och köper först i butiken gäller ångerrätten normalt inte.'),('Vad kostar en webbshop för en butik?','Gör du den själv betalar du plattformens månadsavgift och lägger din egen tid. Hos SveBlush kostar en färdig webbshop 6 990 kr en gång och 449 kr i månaden exkl. moms. Shopifys avgift och kortavgifterna betalas direkt till Shopify.')]),
}
def words(s): return len(re.sub('<[^>]+>','',s).split())
def strip(s): return html.unescape(re.sub('<[^>]+>','',s)).strip()
def dash(b):
    b=re.sub(r'(<h[1-6][^>]*>[^<]*?)\s[–—]\s',lambda m:m.group(1)+': ',b)
    b=re.sub(r'(</strong>|</b>)\s[–—]\s',r'\1: ',b)
    for t in ['det här ska finnas med','så skapar du den gratis','så testar du gratis']: b=b.replace(' – '+t,': '+t)
    b=b.replace('&nbsp;– ',', ').replace(' – ',', ').replace(' — ',', ')
    return b
out={}
for h,c in C.items():
    a=arts[h]; b=a['body']
    b=re.sub(r'\s*<script type="application/ld\+json">.*?</script>','',b,flags=re.S)
    b=b.replace('Konsumentverket har en bra genomgång av vad som gäller.','Konsumentverket har en bra genomgång av <a href="https://www.konsumentverket.se/marknadsratt-foretag/informationskrav-vid-distansavtal-regler-for-foretag/" target="_blank" rel="noopener">informationskrav vid distansavtal</a>.')
    # first paragraph
    m=re.search(r'<p>.*?</p>',b,re.S)
    old=m.group(0); rest=''
    s=re.search(r'(Nedan går vi igenom[^<]*|Här är vad som ska[^<]*|Här går vi igenom[^<]*)$',strip(old))
    if s and 'Här går vi igenom alla fyra' not in s.group(1): rest='<p>'+s.group(1)+'</p>'
    b=b[:m.start()]+'<p>'+c['ans']+'</p>'+rest+b[m.end():]
    # FAQ parse
    qa=[]; fm=re.search(r'<h2>Vanliga frågor</h2>(.*?)(?=<h2|$)',b,re.S)
    if fm:
        sec=fm.group(1)
        for q,an in re.findall(r'<h3>(.*?)</h3>\s*<p>(.*?)</p>',sec,re.S): qa.append((strip(q),an.strip()))
        for q,an in re.findall(r'<p><strong>(.*?)</strong><br>(.*?)</p>',sec,re.S): qa.append((strip(q),an.strip()))
        b=b[:fm.start()]+'@@FAQ@@'+b[fm.end():]
    else:
        i=b.find('<h2>Sammanfattning</h2>')
        b=(b[:i]+'@@FAQ@@\n'+b[i:]) if i>=0 else b+'@@FAQ@@'
    qa+= [(q,a2) for q,a2 in c['faq']]
    qa=[(dash(q),dash(x)) for q,x in qa[:5]]
    hubhtml=''.join(p for key,p in c['hubs'] if key not in b)
    faqhtml=hubhtml+'\n<h2>Vanliga frågor</h2>\n'+''.join(f'<h3>{q}</h3>\n<p>{an}</p>\n' for q,an in qa)
    b=b.replace('@@FAQ@@',faqhtml)
    # sources
    src=[];seen=set()
    for href,txt in re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>',b,re.S):
        if 'sveblush' in href or href in seen: continue
        seen.add(href); t=strip(txt) or href.split('/')[2]
        dom=href.split('/')[2].replace('www.','')
        src.append(f'<li><a href="{href}" target="_blank" rel="noopener">{t}</a> ({dom})</li>')
    b=b.rstrip()
    if src: b+='\n<h2>Källor</h2>\n<ul>\n'+'\n'.join(src)+'\n</ul>'
    b+='\n'+UPD
    b=dash(b)
    schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(an)}} for q,an in qa]}
    b+='\n<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>'
    out[h]=dict(id=a['id'],title=dash(c.get('title',a['title'])),seo=c['seo'],body=b,
        stats=dict(ans_words=words(c['ans']),seo_len=len(c['seo']),faq=len(qa),src=len(src),dashes=b.count(' – ')+b.count(' — '),old_words=words(a['body']),new_words=words(b),hemsidor='/pages/hemsidor' in b))
    open(f'/home/claude/seo/ny/{h}.html','w').write(b)
json.dump(out,open('/home/claude/seo/ny/out.json','w'),ensure_ascii=False)
for h,o in out.items(): print(h,o['title'],o['stats'])
