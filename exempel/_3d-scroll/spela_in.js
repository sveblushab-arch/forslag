// skärminspelning ruta för ruta: node spela.js <utmapp> <bredd> <höjd> <dpr> <del> <delar>
const {chromium}=require('playwright');const [,,ut,w,h,dpr,del,delar]=process.argv;const FPS=60,T=8.4;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+dpr,isMobile:+w<800,hasTouch:+w<800});
await p.goto('http://localhost:8099/exempel/kaffebar/?film=1');await p.waitForFunction(()=>document.documentElement.dataset.klar);
await p.evaluate(()=>document.querySelectorAll('img').forEach(i=>i.loading='eager'));await p.waitForTimeout(800);
const m=await p.evaluate(()=>({st:document.querySelector('#stank').offsetTop,sh:document.querySelector('#stank').offsetHeight,H:innerHeight}));
const P=q=>m.st+q*(m.sh-m.H);
const K=[[0,0],[1.1,0],[2.7,m.H*1.02],[3.1,m.H*1.08],[4.7,P(0)],[5.3,P(.09)],[6.3,P(.33)],[6.9,P(.42)],[8.0,P(.72)],[8.4,P(.76)]];
// monoton kubisk kurva: aldrig baklänges, inga ryck
const n=K.length,d=[],s=[];for(let i=0;i<n-1;i++)d[i]=(K[i+1][1]-K[i][1])/(K[i+1][0]-K[i][0]);s[0]=0;s[n-1]=d[n-2];for(let i=1;i<n-1;i++)s[i]=d[i-1]*d[i]<=0?0:2*d[i-1]*d[i]/(d[i-1]+d[i]);
const Y=t=>{let i=0;while(i<n-2&&t>K[i+1][0])i++;const H=K[i+1][0]-K[i][0],u=(t-K[i][0])/H;return (2*u**3-3*u*u+1)*K[i][1]+(u**3-2*u*u+u)*H*s[i]+(-2*u**3+3*u*u)*K[i+1][1]+(u**3-u*u)*H*s[i+1]};
const N=Math.round(T*FPS);for(let f=+del;f<N;f+=+delar){await p.evaluate(([t,y])=>{film(t,y);return new Promise(r=>requestAnimationFrame(()=>r()))},[2+f/FPS,Y(f/FPS)]);await p.screenshot({path:`${ut}/${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:94});}
await b.close()})()
