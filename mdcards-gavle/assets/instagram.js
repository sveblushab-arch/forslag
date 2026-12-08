// MDcards – Instagram-flödet på sidan.
// AUTOMATISKT: när MDcards kopplat sitt Instagram (Behold.so, gratis) sätts MD_IG_FEED till flödets JSON-adress,
// så visas alltid de 6 senaste inläggen, utan att någon gör något. Utan adress visas de senaste vi lagt in för hand.
(function(){
var FEED=window.MD_IG_FEED||"",B=window.MD_BASE||"",N=6,g=document.getElementById("iggrid");if(!g)return;
var REDAN=[["DgnuliZg501","reel"],["DgYMAcEhucD","reel"],["DgXFs__OzLE","reel"],["DgDWxjaqx4A","reel"],["Dfu-hLygmTc","reel"],["DfptIJqgSHS","reel"]].map(function(x){return{url:"https://www.instagram.com/"+x[1]+"/"+x[0]+"/",img:B+"bilder/ig/"+x[0]+".webp",video:true,text:"Inlägg från @mdcards.se"}});
function esc(t){return String(t||"").replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
function rita(l){g.innerHTML=l.slice(0,N).map(function(p){return '<a class="igt" href="'+esc(p.url)+'" target="_blank" rel="noopener" aria-label="'+esc(p.text)+'"><img loading="lazy" src="'+esc(p.img)+'" alt="'+esc(p.text)+'">'+(p.video?'<span class="igv" aria-hidden="true">▶</span>':'')+'</a>'}).join("")}
rita(REDAN);
if(!FEED||!window.fetch)return;
fetch(FEED,{cache:"no-cache"}).then(function(r){return r.ok?r.json():null}).then(function(d){
 var a=d&&(d.posts||d);if(!a||!a.length)return;
 rita(a.map(function(p){var s=p.sizes||{},m=(s.medium||s.small||{}).mediaUrl;return{url:p.permalink,img:m||p.thumbnailUrl||p.mediaUrl,video:p.mediaType==="VIDEO",text:(p.prunedCaption||p.caption||"Inlägg från @mdcards.se").slice(0,120)}}).filter(function(p){return p.img&&p.url}))
}).catch(function(){})})();
