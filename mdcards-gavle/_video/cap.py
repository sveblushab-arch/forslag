import asyncio
from playwright.async_api import async_playwright
FIX="""document.querySelectorAll('.prev').forEach(e=>e.remove());
const W=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=W.nextNode()){n.nodeValue=n.nodeValue.replace('Kortet dras först när vi bekräftat att allt finns i lager.','Kort, Klarna, Apple Pay eller Google Pay i Shopifys säkra kassa.').replace(' Kortet dras först när vi bekräftat att boxen finns.',' Lagret uppdateras direkt från butiken.')}
document.querySelectorAll('.cd,.dock').forEach(e=>e.remove());"""
async def main():
    css=open('fonts.css').read()
    async with async_playwright() as p:
        b=await p.chromium.launch()
        async def page(w,h,s):
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=s)
            await pg.route('**/*',lambda r: r.abort() if r.request.url.startswith('http') else r.continue_())
            await pg.goto('file:///home/claude/forslag/mdcards-gavle/webbshop/index.html')
            await pg.add_style_tag(content=css);await pg.wait_for_timeout(1200);await pg.evaluate(FIX)
            await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(400)
            # freeze hero animations at nice pose
            await pg.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1500})")
            return pg
        m=await page(390,844,2.5)
        await m.screenshot(path='m_full.jpg',full_page=True,clip={'x':0,'y':0,'width':390,'height':6000},type='jpeg',quality=92)
        print('mobile h',await m.evaluate("document.documentElement.scrollHeight"))
        for sid in ['sortiment','presentkort','event','hitta']:
            print(sid,await m.evaluate(f"document.getElementById('{sid}')?.getBoundingClientRect().top+scrollY"))
        d=await page(1440,900,1.5)
        await d.screenshot(path='d_hero.jpg',type='jpeg',quality=92)
        y=await d.evaluate("document.getElementById('sortiment').getBoundingClientRect().top+scrollY")
        await d.evaluate(f"scrollTo(0,{y}-20)");await d.wait_for_timeout(500);await d.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1500})")
        await d.screenshot(path='d_sort.jpg',type='jpeg',quality=92)
        for name,q in [('d_grad','Graderade'),('d_lose','Lösa kort')]:
            y=await d.evaluate("(()=>{const h=[...document.querySelectorAll('#grid h3, #grid h2, .sec h3, h3')].find(e=>e.textContent.trim().startsWith('%s'));return h?h.getBoundingClientRect().top+scrollY:0})()" % q)
            print(name,y)
            if y:
                await d.evaluate(f"scrollTo(0,{y}-110)");await d.wait_for_timeout(500);await d.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=1500})")
                await d.screenshot(path=name+'.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
