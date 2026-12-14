(function(){
const MODE=window.MD_MODE||"reservera",B=window.MD_BASE||"",SHOP=MODE==="shop",MAX=2;
const P=(window.MD_P||[]).filter(p=>SHOP||!p.kort),H=window.MD_H,EV=window.MD_EVS||window.MD_EV;
// Shopify-läge (temat på mdcards.se): pris, lager och variant kommer från Shopify. Handle i Shopify = id i produkter.js.
const SH=window.MD_SHOP,GIFT={};
function shAp(p,s){p.v=s.v;p.pris=s.pris;p.antal=s.antal;p.status=!s.av?"s":(s.antal!=null&&s.antal<=3?"f":"i");if(s.bild){p.bild=s.bild;p.bilder=s.bilder&&s.bilder.length?s.bilder:[s.bild]}}
if(SH){const TM={"Graderat kort":"grad","Löst kort":"kort","Elite Trainer Box":"etb","Kollektion":"kol","Booster och display":"boo"};
 for(let i=P.length-1;i>=0;i--){const s=SH[P[i].id];if(s)shAp(P[i],s);else P.splice(i,1)}
 Object.entries(SH).forEach(([h,s])=>{if(s.gift){(s.vs||[]).forEach(v=>{const a=parseInt(v.p,10);if(a)GIFT[a]=v.id});return}
  const t=TM[s.typ];if(!t||P.find(p=>p.id===h))return;const p={id:h,typ:t,kort:t==="grad"||t==="kort",namn:s.namn,sort:s.typ,info:s.text};shAp(p,s);P.push(p)})}
const TYP={...(SHOP?{grad:"Graderade kort",kort:"Lösa kort"}:{}),etb:"Elite Trainer Box",kol:"Kollektioner",boo:"Boosters & displayer"};
const ST={i:["I butiken",""],f:["Få kvar","few"],s:["Slut","out"],k:["Kommer snart","soon"]};
const $=s=>document.querySelector(s),esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const kr=n=>n==null?"Fråga i butiken":n.toLocaleString("sv-SE")+" kr";
const img=b=>!b?"":/^(https?:)?\/\//.test(b)?b:window.MD_ASSET?window.MD_ASSET+"md-"+b.replace(/\//g,"-")+(b.includes(".")?"":".webp"):B+"bilder/"+b+(b.includes(".")?"":".webp");
const LT="https://limitlesstcg.com/cards/",db=p=>p.kod?LT+p.kod:p.jp?LT+"jp":LT,sn=k=>(window.MD_SET||{})[k]||k;
const IC={pack:'<path d="M7 3h10l1 3v15H6V6z"/><path d="M6 7h12M9 3v4m6-4v4" />',star:'<path d="m12 3 2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.5 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',sleeve:'<rect x="5" y="3" width="11" height="16" rx="2"/><path d="M8 21h11V6"/>',bolt:'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',dice:'<rect x="4" y="4" width="16" height="16" rx="3"/><circle cx="9" cy="9" r="1.3"/><circle cx="15" cy="15" r="1.3"/><circle cx="15" cy="9" r="1.3"/><circle cx="9" cy="15" r="1.3"/>',box:'<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'};
const svg=k=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">${IC[k]||IC.box}</svg>`;
// lager: antal i butiken styr status och hur många man får reservera
const LS=v=>v.antal==null?v.status:v.antal>3?"i":v.antal>0?"f":v.kommer?"k":"s";
function lager(o){P.forEach(p=>{const v=o&&o[p.id];if(!v)return;if(v.antal!=null)p.antal=+v.antal;if(v.pris!==undefined&&v.pris!==null&&v.pris!=="")p.pris=+v.pris;const s=LS(v);if(s)p.status=s})}
const MAXP=p=>Math.max(1,Math.min(MAX,p.antal??MAX));
if(window.MD_LAGER_URL){/* hämtas nedan */}else{try{lager(JSON.parse(localStorage.getItem("mdcards_lager")||"{}"))}catch(e){}}
// öppet nu + tider
(function(){const n=new Date(),d=(n.getDay()+6)%7,h=n.getHours()+n.getMinutes()/60,[,a,b]=H[d],op=h>=a&&h<b;
 $("#otext").textContent=op?"Öppet nu · stänger "+b+":00":"Stängt · öppnar "+(h<a?a:H[(d+1)%7][1])+":00";if(!op)$("#odot").classList.add("c");
 $("#hrs").innerHTML=H.map((r,i)=>`<tr${i===d?' class="today"':''}><td>${r[0]}${i===d?" (i dag)":""}</td><td>${r[1]}–${r[2]}</td></tr>`).join("")})();
// sortiment
let F="alla";
let Q="",O="std";const ANT=k=>P.filter(p=>k==="alla"||p.typ===k).length;
$("#fil").innerHTML=[["alla","Allt"],...Object.entries(TYP)].filter(([k])=>ANT(k)).map(([k,v],i)=>`<button type="button" data-f="${k}" aria-pressed="${i===0}">${v}${SHOP?` <span class="ant">${ANT(k)}</span>`:""}</button>`).join("");
if($("#sok"))$("#sok").addEventListener("input",e=>{Q=e.target.value.trim().toLowerCase();rita()});
if($("#ord"))$("#ord").addEventListener("change",e=>{O=e.target.value;rita()});
$("#fil").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;F=b.dataset.f;$("#fil").querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));rita()});
function knappar(p,stor){const c=stor?"btn":"btn sm";
 if(p.status==="s")return `<button class="${c}" type="button" data-bev="${p.id}">Bevaka – säg till när den finns</button>`;
 if(SHOP&&p.kort&&p.pris)return `<button class="${c} red" type="button" data-kop="${p.id}">Köp nu</button><button class="${c} ghost" type="button" data-bud="${p.id}">Föreslå pris</button>`;
 if(SHOP&&p.pris)return `<button class="${c} red" type="button" data-add="${p.id}">Lägg i varukorgen</button>`;
 return `<button class="${c} red" type="button" data-res="${p.id}">Reservera</button>`}
function rita(){let l=P.filter(p=>(F==="alla"||p.typ===F)&&(!Q||[p.namn,p.sort,p.kset,p.nr,p.sprak,p.grad].join(" ").toLowerCase().includes(Q)));
 l=[...l].sort((a,b)=>a.pris==null?1:b.pris==null?-1:(O==="lag"?a.pris-b.pris:b.pris-a.pris));
 if($("#antal"))$("#antal").textContent=l.length+" "+(l.length===1?"produkt":"produkter");
 const kort1=p=>{const[s,c]=ST[p.status]||ST.i;return `<article class="p" data-open="${p.id}" tabindex="0" aria-label="${esc(p.namn)}"><div class="im${p.bilder&&p.bilder[1]?" har2":""}"><img loading="lazy" src="${img(p.bild)}" alt="${esc(p.namn+" "+p.sort)}">${p.bilder&&p.bilder[1]?`<img class="alt" loading="lazy" src="${img(p.bilder[1])}" alt="" aria-hidden="true">`:""}<span class="holo"></span><span class="st ${c}">${s}</span>${p.grad?`<span class="gb">${esc(p.grad)}</span>`:""}${p.sprak&&p.sprak!=="Engelska"?`<span class="lb">${esc(p.sprak)}</span>`:""}${p.kort?(p.pris?'<span class="nyb sam">Föreslå pris</span>':""):p.nytt?'<span class="nyb">Nytt set</span>':p.samlar?'<span class="nyb sam">Samlarobjekt</span>':""}</div>
 <div class="bd"><span class="typ">${esc(p.kort?(p.grad?"Graderat "+p.grad:p.sall):p.sort)}</span><h3>${esc(p.namn)}</h3>${p.kort&&p.kset?`<span class="kset">${esc(p.kset)} · ${esc(p.nr)}</span>`:""}<button class="link" type="button" data-open="${p.id}">${p.kort?"Se kortet →":p.inn?"Se vad som finns i "+(p.typ==="etb"?"boxen":"förpackningen")+" →":"Mer info →"}</button><div class="pr">${kr(p.pris)}${p.pris?"<small>inkl. moms</small>":""}</div>
 <div class="act">${knappar(p)}</div>${p.kod?`<a class="dbl2" href="${db(p)}" target="_blank" rel="noopener">${p.typ==="kol"?"Korten i paketen":"Alla kort i setet"} ↗</a>`:p.flera||p.jp?`<a class="dbl2" href="#" data-vis="${p.id}">Se vad som kan dras ↗</a>`:p.kort?`<span class="dbl2" style="text-decoration:none">${p.ex?"Exempel, byts mot butikens kort":p.grad?"Graderat · ett exemplar":"Ett exemplar"}</span>`:`<span class="dbl2" aria-hidden="true">&nbsp;</span>`}</div></article>`};
 const ORD=SHOP?["etb","boo","kol","grad","kort"]:Object.keys(TYP);
 const html=(F==="alla"&&!Q&&O==="std")?ORD.map(k=>{const g=l.filter(p=>p.typ===k);return g.length?`<h3 class="gh"><span>${TYP[k]}</span><small>${g.length}</small><button type="button" class="link" data-gf="${k}">Visa bara dessa →</button></h3>`+g.map(kort1).join(""):""}).join(""):l.map(kort1).join("");
 $("#grid").innerHTML=html||`<p class="empty">Inget matchar. Testa ett annat ord.</p>`}
$("#grid").addEventListener("click",e=>{const g=e.target.closest("[data-gf]");if(!g)return;e.stopPropagation();const b=$(`#fil [data-f="${g.dataset.gf}"]`);if(b){b.click();$("#fil").scrollIntoView({behavior:"smooth",block:"start"})}},true);
rita();
$("#grid").addEventListener("pointermove",e=>{const c=e.target.closest(".p");if(!c)return;const r=c.getBoundingClientRect();c.style.setProperty("--hx",((e.clientX-r.left)/r.width*100)+"%")});
$("#grid").addEventListener("click",e=>{const v=e.target.closest("[data-vis]");if(v){e.preventDefault();visa(fp(v.dataset.vis));return}if(e.target.closest(".dbl2"))return;const a=e.target.closest("[data-add],[data-res],[data-bev],[data-kop],[data-bud]");if(a){e.stopPropagation();akt(a);return}
 const o=e.target.closest("[data-open]");if(o)visa(fp(o.dataset.open))});
$("#grid").addEventListener("keydown",e=>{if(e.key==="Enter"&&e.target.matches(".p"))visa(fp(e.target.dataset.open))});
const fp=id=>P.find(x=>x.id===id);
// produktsida
const ps=$("#ps");ps.addEventListener("click",e=>{if(e.target===ps||e.target.closest("[data-x]"))ps.close()});
function visa(p){const[s,c]=ST[p.status]||ST.i,set=p.set;
 let inn=p.inn?`<h3 class="h4">I ${p.typ==="etb"?"boxen":"förpackningen"}</h3><div class="tiles">${p.inn.map(([k,n,t,u],i)=>`<div class="tile${i<2?" hl":""}">${svg(k)}${n!=null?`<b>${n}</b>`:""}<span>${esc(t)}</span>${u?`<small>${esc(u)}</small>`:""}</div>`).join("")}</div>`:`<h3 class="h4">I förpackningen</h3><div class="dbl"><p>Fråga oss i butiken, så visar vi exakt vad som ingår i den här utgåvan.</p></div>`;
 let om=set?`<h3 class="h4">Om setet</h3><div class="pack"><div class="pk"><i>10+1</i></div><div><b>Varje boosterpaket</b><p>${esc(set.paket)}</p></div></div><p style="margin:14px 0 0">${esc(set.om)}</p><div class="facts"><div><small>Serie</small><b>${esc(set.serie)}</b></div>${set.release?`<div><small>Släpptes</small><b>${esc(set.release)}</b></div>`:""}</div><small style="color:var(--mut)">Kort att jaga</small><div class="chase">${set.chase.map(x=>`<span>★ ${esc(x)}</span>`).join("")}</div>`:"";
 let alla=p.kod?`<h3 class="h4">${p.typ==="kol"?"Korten i paketen":"Alla kort i setet"}</h3><div class="dbl"><p>${p.typ==="kol"?`Paketen i den här kollektionen är från ${esc(sn(p.kod))} enligt kartongen. Här ser du varje kort som kan dyka upp, med bild och nummer.`:`Här ser du alla ${esc(sn(p.kod))}-kort som kan dyka upp i paketen, med bild och nummer.`}</p><a class="btn sm ghost" href="${db(p)}" target="_blank" rel="noopener">Se alla kort i ${esc(sn(p.kod))} ↗</a></div>`
  :p.flera?`<h3 class="h4">Vilket set vill du dra från?</h3><div class="dbl"><p>Lösa paket kommer från olika set. Fråga i butiken vilka som finns just nu, och se här vad som kan dras i varje set.</p><div class="setl">${p.flera.map(k=>`<a href="${LT+k}" target="_blank" rel="noopener">${esc(sn(k))} ↗</a>`).join("")}</div></div>`
  :p.jp?`<h3 class="h4">Korten i de japanska seten</h3><div class="dbl"><p>Vi har olika japanska boosterboxar. Fråga vilka som finns inne, och se korten för varje japanskt set här.</p><a class="btn sm ghost" href="${db(p)}" target="_blank" rel="noopener">Se japanska set ↗</a></div>`
  :`<h3 class="h4">Korten i paketen</h3><div class="dbl"><p>Paketen i den här utgåvan varierar. Fråga oss i butiken, så visar vi vilka set som ingår.</p></div>`;
 if(p.kort){inn="";om="";const F2=[["Set",p.kset],["Nummer",p.nr],["Sällsynthet",p.sall],["Språk",p.sprak],[p.grad?"Gradering":"Skick",p.grad||p.skick||"Se bilderna"],["Antal","1 exemplar"]].filter(x=>x[1]);alla=`<h3 class="h4">Om kortet</h3><div class="facts">${F2.map(([a,b])=>`<div><small>${a}</small><b>${esc(b)}</b></div>`).join("")}</div><div class="dbl"><p>${p.grad?`Graderat och förseglat av ${esc(p.grad.split(" ")[0])}. Det är exakt det här kortet du får, i sitt fodral.`:"Kortet på bilderna är exakt det du får, fotat ur sleeven fram och bak."} Vill du se det i verkligheten först, kom förbi butiken.${p.pris?" Prisförslag besvaras inom 24 timmar.":" Priset sätts i butiken, reservera så hör vi av oss."}</p></div>`}
 if(!p.kort&&p.info)om+=`<div class="dbl" style="margin-top:12px"><p>${esc(p.info)}</p></div>`;
 $("#psBody").innerHTML=`<div class="psl"><div class="bg" style="background-image:url('${img(p.bild)}')"></div><img id="psImg" src="${img(p.bild)}" alt="${esc(p.namn+" "+p.sort)}">${p.bilder&&p.bilder.length>1?`<div class="thumbs" role="group" aria-label="Fler bilder">${p.bilder.map((b,i)=>`<button type="button" class="th${i?"":" on"}" data-th="${b}" aria-label="${p.kort?(i?"Baksida":"Framsida"):(i?"Baksidan av förpackningen":"Framsidan")}"><img src="${img(b)}" alt=""><span>${p.kort?(i?"Baksida":"Framsida"):(i?"Baksida":"Framsida")}</span></button>`).join("")}</div>`:""}</div>
 <div class="psr"><span class="typ">${esc(p.sort)}</span><h2>${esc(p.namn)}</h2><div class="prow"><span class="pr">${kr(p.pris)}</span><span class="st ${c}">${s}</span></div>
 <div class="cta">${knappar(p,true)}${p.kort?`<small style="color:var(--mut)">Köp nu = kortet är ditt direkt. Föreslå pris = MDcards svarar inom 24 timmar. Hämta i butiken eller få det skickat med PostNord.</small>`:SHOP&&p.pris&&p.status!=="s"?`<small style="color:var(--mut)">Hämta i butiken eller få den hemskickad med PostNord.${SH?" Betala tryggt i Shopifys kassa.":" Kortet dras först när vi bekräftat att den finns i lager."} Max ${MAX} per kund.</small>`:`<small style="color:var(--mut)">Vi bekräftar att den finns och lägger undan den. Du betalar när du hämtar. Max ${MAX} per kund.</small>`}</div>
 ${inn}${om}${alla}</div>`;
 ps.showModal();$("#psBody").scrollTop=0}
$("#psBody").addEventListener("click",e=>{const t=e.target.closest("[data-th]");if(t){const u=img(t.dataset.th);$("#psImg").src=u;const bg=$("#psBody .psl .bg");if(bg)bg.style.backgroundImage=`url('${u}')`;$("#psBody").querySelectorAll(".th").forEach(x=>x.classList.toggle("on",x===t));return}const a=e.target.closest("[data-add],[data-res],[data-bev],[data-kop],[data-bud]");if(!a)return;ps.close();akt(a)});
// formulärdialog (reservera/bevaka)
const dlg=$("#dlg");dlg.addEventListener("click",e=>{if(e.target===dlg||e.target.closest("[data-close]"))dlg.close()});
function dl(p,html){$("#dImg").src=img(p.bild);$("#dTyp").textContent=p.sort;$("#dNamn").textContent=p.namn;$("#dBody").innerHTML=html;dlg.showModal()}
function res(p){dl(p,`<form id="rf"><p style="margin:0;color:var(--mut)">Vi kollar lagret och lägger undan den åt dig. Du betalar när du hämtar i butiken.</p>
 <label for="rAnt">Antal</label><select id="rAnt"><option>1</option><option>2</option></select>
 <label for="rNamn">Namn</label><input id="rNamn" autocomplete="name" required>
 <label for="rMejl">E-post</label><input id="rMejl" type="email" autocomplete="email" required>
 <label for="rTel">Mobilnummer</label><input id="rTel" type="tel" autocomplete="tel" required>
 <label for="rDag">När vill du hämta?</label><select id="rDag"><option>I dag</option><option>I morgon</option><option>Inom 3 dagar</option></select>
 <p style="margin:16px 0 0"><button class="btn red" type="submit" style="width:100%">Skicka reservation</button></p><p class="note" id="rOk" hidden></p></form>`);
 $("#rf").addEventListener("submit",e=>{e.preventDefault();if(SH)return skicka("Reservation: "+p.namn,{namn:$("#rNamn").value,mejl:$("#rMejl").value,tel:$("#rTel").value,text:`Vill reservera ${$("#rAnt").value} st ${p.namn} (${p.sort}). Hämtar: ${$("#rDag").value}.`},"#rOk","<b>Tack!</b> Reservationen är skickad till MDcards. De kollar lagret och mejlar dig när den är undanlagd.");const n=$("#rOk");n.hidden=false;n.classList.add("ok");n.innerHTML="<b>Förhandsvisning:</b> reservationen mejlas till MDcards. De kollar lagret och mejlar dig när den är undanlagd."})}
function akt(a){const d=a.dataset;d.add?add(d.add):d.res?res(fp(d.res)):d.bev?bev(fp(d.bev)):d.kop?kop(d.kop):bud(fp(d.bud))}
function kop(id){if(!C.find(x=>x.id===id))C.push({id,n:1});uppd();if(SH){korg(0);return kassa()}spark();korg(1)}
function bud(p){const min=Math.ceil(p.pris*.5);dl(p,`<form id="uf"><p style="margin:0;color:var(--mut)">Utropspris <b style="color:#fff">${kr(p.pris)}</b>. Lägg ett eget prisförslag, så svarar MDcards inom 24 timmar. Säger de ja får du en betallänk i mejlen, och kortet läggs undan åt dig i 48 timmar.</p>
<label for="uB">Ditt prisförslag (kr)</label><input id="uB" type="number" inputmode="numeric" min="${min}" max="${p.pris-1}" required placeholder="t.ex. ${Math.round(p.pris*.85/10)*10}"><small style="color:var(--mut)">Lägst ${kr(min)}. Vill du betala fullt pris, tryck Köp nu i stället.</small>
<label for="uN">Namn</label><input id="uN" autocomplete="name" required><label for="uM">E-post</label><input id="uM" type="email" autocomplete="email" required><label for="uT">Mobilnummer (valfritt)</label><input id="uT" type="tel" autocomplete="tel">
<p style="margin:16px 0 0"><button class="btn red" type="submit" style="width:100%">Skicka prisförslag</button></p><p class="note" id="uOk" hidden></p></form>`);
 $("#uf").addEventListener("submit",e=>{e.preventDefault();if(SH)return skicka("Prisförslag: "+p.namn,{namn:$("#uN").value,mejl:$("#uM").value,tel:$("#uT").value,text:`Prisförslag ${$("#uB").value} kr på ${p.namn} (${p.sort}, utropspris ${p.pris} kr, artikel ${p.id}).`},"#uOk",`<b>Tack!</b> Ditt förslag på ${kr(+$("#uB").value)} är skickat. MDcards svarar inom 24 timmar.`);const n=$("#uOk");n.hidden=false;n.classList.add("ok");n.innerHTML=`<b>Förhandsvisning:</b> förslaget på ${kr(+$("#uB").value)} mejlas till MDcards. De svarar ja, nej eller med ett motbud. Vid ja skickar de en betallänk från Shopify, och du hämtar eller får kortet hemskickat.`})}
function bev(p){dl(p,`<form id="bf"><p style="margin:0;color:var(--mut)">Den är slut just nu. Lämna din e-post så hör vi av oss när den är tillbaka.</p><label for="bM">E-post</label><input id="bM" type="email" required><p style="margin:16px 0 0"><button class="btn" type="submit" style="width:100%">Bevaka</button></p><p class="note" id="bOk" hidden>Förhandsvisning: på den riktiga sidan får du ett mejl när den är tillbaka.</p></form>`);$("#bf").addEventListener("submit",e=>{e.preventDefault();if(SH)return skicka("Bevaka: "+p.namn,{mejl:$("#bM").value,text:`Vill ha ett mejl när ${p.namn} (${p.sort}, ${p.id}) finns igen.`},"#bOk","<b>Tack!</b> Du får ett mejl från MDcards när den är tillbaka.");$("#bOk").hidden=false})}
// Shopify: formulär mejlas till butiken via Shopifys kontaktformulär, kassan är Shopifys
async function kontakt(amne,f){const d=new URLSearchParams({form_type:"contact",utf8:"✓","contact[name]":f.namn||"","contact[email]":f.mejl,"contact[phone]":f.tel||"","contact[body]":amne+"\n\n"+f.text});
 const r=await fetch("/contact",{method:"POST",body:d,headers:{"Content-Type":"application/x-www-form-urlencoded"}});if(!r.ok||/challenge/.test(r.url))throw new Error("captcha")}
function skicka(amne,f,ok,klar){const n=$(ok),b=n.closest("form").querySelector("[type=submit]");b.disabled=true;b.textContent="Skickar …";
 kontakt(amne,f).then(()=>{n.hidden=false;n.classList.add("ok");n.innerHTML=klar;b.textContent="Skickat ✓"}).catch(()=>{b.disabled=false;b.textContent="Försök igen";n.hidden=false;n.classList.remove("ok");
  n.innerHTML=`Det gick inte att skicka härifrån. <a href="mailto:${window.MD_MEJL||""}?subject=${encodeURIComponent(amne)}&body=${encodeURIComponent(f.text+"\n\n"+(f.namn||"")+" "+(f.tel||""))}">Skicka som mejl i stället</a>.`})}
async function kassa(extra){const b=$("#drF .btn");if(b){b.disabled=true;b.textContent="Öppnar kassan …"}
 const items=C.map(x=>({id:fp(x.id).v,quantity:x.n})).concat(extra||[]);
 try{await fetch("/cart/clear.js",{method:"POST",headers:{"Content-Type":"application/json"}});
  const r=await fetch("/cart/add.js",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({items})});
  if(!r.ok){const j=await r.json().catch(()=>({}));throw new Error(j.description||"En vara finns inte i lager längre.")}location.href="/checkout"}
 catch(e){if(b){b.disabled=false;b.textContent="Till kassan"}const m=document.createElement("p");m.className="note";m.textContent=(e.message||"Något gick fel.")+" Ladda om sidan och försök igen, eller ring butiken.";$("#drB").appendChild(m)}}
// varukorg (bara webbshop)
let C=[];
function add(id){const r=C.find(x=>x.id===id);if(r){if(r.n<MAXP(fp(id)))r.n++}else C.push({id,n:1});uppd();spark();korg(0)}
function spark(){if(matchMedia("(prefers-reduced-motion: reduce)").matches)return;const b=document.querySelector(".cartb");if(!b)return;const r=b.getBoundingClientRect();for(let i=0;i<14;i++){const s=document.createElement("i");s.className="spk";s.style.left=r.left+r.width/2+"px";s.style.top=r.top+r.height/2+"px";s.style.setProperty("--dx",(Math.random()*160-80)+"px");s.style.setProperty("--dy",(Math.random()*120-20)+"px");document.body.appendChild(s);setTimeout(()=>s.remove(),900)}}
function uppd(){const n=C.reduce((s,x)=>s+x.n,0);document.querySelectorAll(".cartN").forEach(e=>e.textContent=n)}
const sum=()=>C.reduce((s,x)=>s+x.n*fp(x.id).pris,0);
let gc=0;
let LEV="hamta";const FRAKT=window.MD_FRAKT??79,frakt=()=>LEV==="postnord"?FRAKT:0;
function korg(steg){if(!SHOP)return;if(SH&&steg>0)return kassa();const d=$("#drawer");d.classList.add("on");$("#shade").classList.add("on");
 const st=`<div class="steps">${[0,1,2].map(i=>`<span class="${i<=steg?"on":""}"></span>`).join("")}</div>`;
 if(!C.length){$("#drB").innerHTML=st+'<p class="empty">Varukorgen är tom.</p>';$("#drF").innerHTML="";return}
 if(steg===0){$("#drB").innerHTML=st+C.map(x=>{const p=fp(x.id);return `<div class="ci"><img src="${img(p.bild)}" alt=""><div><b style="font-size:14px">${esc(p.namn)}</b><br><small>${esc(p.sort)} · ${kr(p.pris)}</small></div><div class="q"><button type="button" data-q="-1" data-id="${x.id}" aria-label="Färre">−</button><b>${x.n}</b><button type="button" data-q="1" data-id="${x.id}" aria-label="Fler">+</button></div></div>`}).join("")+`<p style="color:var(--mut);font-size:13px">Max ${MAX} av varje, så att fler hinner få.</p>`;
  $("#drF").innerHTML=`<div class="sum"><span>Delsumma</span><span>${kr(sum())}</span></div><button class="btn red" type="button" data-steg="${SH?"kassa":"1"}" style="width:100%">Till kassan</button>${SH?`<p style="color:var(--mut);font-size:12px;margin:8px 0 0">Du väljer hämta i butiken eller PostNord och betalar i Shopifys säkra kassa. Presentkort löses in där.</p>`:""}`}
 if(steg===1){$("#drB").innerHTML=st+`<h3 style="margin:6px 0 4px">Dina uppgifter</h3><form id="kf"><label for="kNamn">Namn</label><input id="kNamn" autocomplete="name" required><label for="kMejl">E-post</label><input id="kMejl" type="email" autocomplete="email" required><label for="kTel">Mobilnummer</label><input id="kTel" type="tel" autocomplete="tel" required>
  <h3 style="margin:18px 0 8px">Leverans</h3><label class="opt"><input type="radio" ${LEV==="hamta"?"checked":""} name="lev" value="hamta"><span><b>Hämta i butiken · 0 kr</b><small>Norra Stapeltorgsgatan 11, Gävle. Vi mejlar när ordern är redo.</small></span></label><label class="opt"><input type="radio" ${LEV==="postnord"?"checked":""} name="lev" value="postnord"><span><b>Hemleverans med PostNord · ${kr(FRAKT)}</b><small>Vi packar och skickar själva från butiken. Spårningslänk kommer i mejlen. (Fraktpriset är ett exempel.)</small></span></label>
  <div id="adr" ${LEV==="postnord"?"":"hidden"}><label for="kAdr">Gatuadress</label><input id="kAdr" autocomplete="street-address"><div style="display:grid;grid-template-columns:1fr 2fr;gap:8px"><div><label for="kPnr">Postnummer</label><input id="kPnr" autocomplete="postal-code" inputmode="numeric"></div><div><label for="kOrt">Ort</label><input id="kOrt" autocomplete="address-level2"></div></div></div></form>`;
  document.querySelectorAll('input[name=lev]').forEach(r=>r.addEventListener("change",()=>{LEV=r.value;korg(1)}));
  $("#drF").innerHTML=`${LEV==="postnord"?`<div class="sum" style="font-weight:500"><span>Frakt PostNord</span><span>${kr(FRAKT)}</span></div>`:""}<div class="sum"><span>Totalt</span><span>${kr(sum()+frakt())}</span></div><button class="btn red" type="button" data-steg="2" style="width:100%">Fortsätt till betalning</button>`}
 if(steg===2){const t=Math.max(0,sum()+frakt()-gc);$("#drB").innerHTML=st+`<h3 style="margin:6px 0 4px">Betalning</h3>
  <label for="gcode">Presentkort eller rabattkod</label><div style="display:flex;gap:8px"><input id="gcode" placeholder="t.ex. MD7K 2Q9X PLMN" autocomplete="off"><button class="btn sm ghost" type="button" id="gUse">Lös in</button></div><p class="note" id="gMsg" hidden></p>
  <div class="dbl" style="margin-top:14px"><p><b style="color:#fff">Kortet dras först när lagret är bekräftat.</b> Beloppet reserveras nu. MDcards kollar att allt finns och drar sedan beloppet. Finns något inte, dras inget för det.</p></div>
  <div class="pay"><span>Visa</span><span>Mastercard</span><span>Apple Pay</span><span>Google Pay</span></div>`;
  $("#drF").innerHTML=`<div class="sum"><span>Att betala</span><span>${kr(t)}</span></div><button class="btn red" type="button" data-steg="3" style="width:100%">Betala ${kr(t)}</button>`}
 if(steg===3){$("#drB").innerHTML=st+`<div class="note ok" style="margin-top:20px"><b>Förhandsvisning:</b> här öppnas Shopifys säkra kassa. Ordern mejlas till MDcards, som bekräftar lagret och drar beloppet. ${LEV==="postnord"?"MDcards packar och skickar med PostNord, och kunden får en spårningslänk i mejlen.":"Kunden får ett mejl när ordern är redo att hämtas."}</div>`;$("#drF").innerHTML=`<button class="btn ghost" type="button" data-stang style="width:100%">Stäng</button>`}}
function stang(){$("#drawer")?.classList.remove("on");$("#shade")?.classList.remove("on")}
if(SHOP){document.querySelectorAll(".cartb").forEach(b=>b.addEventListener("click",e=>{e.preventDefault();korg(0)}));$("#shade").addEventListener("click",stang);
 $("#drawer").addEventListener("click",e=>{if(e.target.closest("[data-x],[data-stang]"))return stang();const q=e.target.closest("[data-q]");if(q){const r=C.find(x=>x.id===q.dataset.id);r.n=Math.min(MAXP(fp(r.id)),r.n+ +q.dataset.q);if(r.n<1)C=C.filter(x=>x!==r);uppd();return korg(0)}
  const s=e.target.closest("[data-steg]");if(s&&s.dataset.steg==="kassa")return kassa();if(s){if(s.dataset.steg==="2"){const f=$("#kf");if(f&&!f.reportValidity())return}return korg(+s.dataset.steg)}
  if(e.target.id==="gUse"){const m=$("#gMsg");m.hidden=false;m.textContent="Förhandsvisning: Shopify kontrollerar koden och drar av saldot direkt. Resten av saldot finns kvar till nästa köp, och samma kod fungerar i butikens kassa."}});
 document.addEventListener("keydown",e=>{if(e.key==="Escape")stang()})}
// riv upp ett paket
if($("#rip")){const rp=$("#rip"),lines=["Kan det vara en Special Illustration Rare?","Mega ex? Det finns bara ett sätt att ta reda på det.","Hit eller bulk – det avgörs i butiken.","Nästa stora dragning kan vara din."];let n=0;
 rp.addEventListener("click",()=>{if(rp.classList.contains("open")){rp.classList.remove("open");return}rp.classList.add("open");$("#ripTxt").textContent=lines[n++%lines.length]})}
// hitta din box
const Q1=[["eevee","Eevee och söta Pokémon",["x-prism-bb","x-prism-poster","fp1","k-sylveon","k-flareon","k-eevee"]],["drake","Drakar och eld",["phantasmal","g-charizard-074","k-charizard-223","k-charizard-349-jp","x-inferno-x"]],["mega","Nya Mega Evolution",["x-mega-display","phantasmal","k-mega-lucario","k-mega-greninja"]],["rocket","Team Rocket",["destined","x-dri-display","k-mewtwo-a","g-houndoom"]],["pika","Pikachu",["surging","k-pikachu-238","g-pikachu-vmax-cn","x-151-bb"]]];
const Q2=[["lag","Under 1 000 kr",x=>x.pris&&x.pris<1000],["mel","1 000–2 000 kr",x=>x.pris>=1000&&x.pris<=2000],["hog","Samlarobjekt",x=>x.pris>2000]];
let v1=null;
if($("#quiz")){const qa=$("#qa");
 const steg1=()=>{qa.innerHTML=`<p class="qq">1. Vad gillar du mest?</p><div class="qo">${Q1.map(([k,t])=>`<button type="button" data-q1="${k}">${t}</button>`).join("")}</div>`};
 const steg2=()=>{qa.innerHTML=`<p class="qq">2. Hur mycket vill du lägga?</p><div class="qo">${Q2.map(([k,t])=>`<button type="button" data-q2="${k}">${t}</button>`).join("")}</div><button class="link" type="button" data-om>← Börja om</button>`};
 const svar=k2=>{const ids=Q1.find(x=>x[0]===v1)[2],f=Q2.find(x=>x[0]===k2)[2];let l=P.filter(p=>ids.includes(p.id)&&f(p)&&p.status!=="s");let alt=false;if(!l.length){l=P.filter(p=>ids.includes(p.id)&&p.status!=="s");alt=true}
  qa.innerHTML=`<p class="qq">${alt?"Inget i den prisklassen, men kolla in:":"Vi tror att du gillar:"}</p><div class="qr">${l.slice(0,3).map(p=>`<button type="button" class="qp" data-open="${p.id}"><img src="${img(p.bild)}" alt=""><span><b>${esc(p.namn)}</b><small>${esc(p.sort)} · ${kr(p.pris)}</small></span></button>`).join("")}</div><button class="link" type="button" data-om>← Börja om</button>`};
 qa.addEventListener("click",e=>{const a=e.target.closest("[data-q1]"),b=e.target.closest("[data-q2]"),o=e.target.closest("[data-open]");if(a){v1=a.dataset.q1;steg2()}else if(b)svar(b.dataset.q2);else if(o)visa(fp(o.dataset.open));else if(e.target.closest("[data-om]"))steg1()});steg1()}
// presentkort
const A=[200,500,1000];let val=500;
$("#amts").innerHTML=A.map(a=>`<button type="button" data-a="${a}" aria-pressed="${a===val}">${a} kr</button>`).join("")+`<button type="button" data-a="eget" aria-pressed="false">Eget belopp</button>`;
$("#amts").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;$("#amts").querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b));$("#egetW").hidden=b.dataset.a!=="eget";if(b.dataset.a!=="eget")val=+b.dataset.a;$("#gcAmt").textContent=val.toLocaleString("sv-SE")+" kr"});
$("#eget").addEventListener("input",e=>{const v=parseInt(e.target.value,10);if(v>0){val=v;$("#gcAmt").textContent=val.toLocaleString("sv-SE")+" kr"}});
$("#giftBtn").addEventListener("click",()=>{if(SH&&GIFT[val])return kassa([{id:GIFT[val],quantity:1}]);$("#giftNote").hidden=false});
if(SH&&Object.keys(GIFT).length){const eg=$('#amts [data-a="eget"]');if(eg)eg.remove()}
// event
const MAN=["jan","feb","mar","apr","maj","jun","jul","aug","sep","okt","nov","dec"];
function ics(e){const d=new Date(e.d),f=x=>x.toISOString().replace(/[-:]/g,"").replace(/\.\d+/,""),t=new Date(d.getTime()+2*36e5);
 return "data:text/calendar;charset=utf-8,"+encodeURIComponent(`BEGIN:VCALENDAR\nVERSION:2.0\nBEGIN:VEVENT\nDTSTART:${f(d)}\nDTEND:${f(t)}\nSUMMARY:MDcards: ${e.t}\nLOCATION:MDcards, Norra Stapeltorgsgatan 11, Gävle\nDESCRIPTION:${e.x}\nEND:VEVENT\nEND:VCALENDAR`)}
const EVR=EV.filter(e=>!e.ex&&new Date(e.d)>new Date()),EVX=(EVR.length||window.MD_EVS)?EVR:EV.filter(e=>e.ex).map((e,k)=>{const n=new Date();n.setDate(n.getDate()+[5,12,20][k%3]);const z=x=>String(x).padStart(2,"0");return {...e,d:n.getFullYear()+"-"+z(n.getMonth()+1)+"-"+z(n.getDate())+"T"+e.d.slice(11)}});const evs=EVX.filter(e=>new Date(e.d)>new Date()).sort((a,b)=>new Date(a.d)-new Date(b.d));
$("#ev").innerHTML=evs.length?evs.map((e,i)=>{const d=new Date(e.d);return `<article class="evp${i===0?" big":""}"><div class="evd"><b>${d.getDate()}</b><span>${MAN[d.getMonth()]}</span><small>kl ${String(d.getHours()).padStart(2,"0")}:${String(d.getMinutes()).padStart(2,"0")}</small></div>
 <div class="evb">${e.ex?'<span class="tag">Exempel</span> ':""}<span class="tag t2">${esc(e.typ)}</span><h3>${esc(e.t)}</h3><p>${esc(e.x)}</p>${i===0?`<div class="cd" data-cd="${e.d}"></div>`:""}<a class="btn sm ghost" href="${ics(e)}" download="mdcards-event.ics">+ Lägg i kalendern</a></div></article>`}).join(""):`<p class="empty">Inga event just nu. Följ oss på Instagram så missar du inget.</p>`;
function tick(){document.querySelectorAll("[data-cd]").forEach(el=>{let ms=new Date(el.dataset.cd)-new Date();if(ms<0)ms=0;const d=Math.floor(ms/864e5),h=Math.floor(ms/36e5)%24,m=Math.floor(ms/6e4)%60,sx=Math.floor(ms/1e3)%60;
 el.innerHTML=[[d,"dagar"],[h,"tim"],[m,"min"],[sx,"sek"]].map(([v,l])=>`<div><b>${String(v).padStart(2,"0")}</b><small>${l}</small></div>`).join("")})}
tick();setInterval(tick,1000);
if(window.MD_LAGER_URL){fetch(window.MD_LAGER_URL,{cache:"no-store"}).then(r=>r.json()).then(o=>{lager(o.lager||o);rita()}).catch(()=>{})}

})();
