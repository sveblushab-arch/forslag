import asyncio,subprocess,sys,os
from playwright.async_api import async_playwright
b=sys.argv[1];cta=sys.argv[2] if len(sys.argv)>2 else 'dela';out=sys.argv[3] if len(sys.argv)>3 else f'ut/{b}_{cta}'
FPS=30;N=360
os.makedirs(os.path.dirname(out) or '.',exist_ok=True)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch();pg=await br.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+os.path.dirname(os.path.abspath(__file__))+f'/social.html?b={b}&cta={cta}');await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(600)
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r',str(FPS),out+'_v.mp4'],stdin=subprocess.PIPE)
        for k in range(N):
            await pg.evaluate(f"render({k/FPS})");await pg.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
            ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close();ff.wait()
        for t,name in [(7.0,'a'),(3.4,'b')]:
            await pg.evaluate(f"render({t})");await pg.evaluate("new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))")
            await pg.screenshot(path=f'{out}_still_{name}.png')
        await br.close()
asyncio.run(main())
# Efter render: python3 ljud.py ljud.wav (en gång) och
# ffmpeg -i <out>_v.mp4 -i ljud.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart <out>.mp4
# Stillbilder: <out>_still_a.png (t=7, kort ute) och _still_b.png (t=3,4, Google-sök).
# Inlägg 1080x1350 = rader 235:1585. Pin 1000x1500 = rader 150:1770 nedskalat.
