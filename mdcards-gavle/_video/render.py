import asyncio,subprocess,sys,os
from playwright.async_api import async_playwright
FPS=30;T=29.0
cuts=[0,5,10,15,20,25,29]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/mdvideo/film.html');await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(800)
        for k in range(len(cuts)-1):
            out=f'part{k}.mp4'
            if os.path.exists(out): continue
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),'tmp_'+out],stdin=subprocess.PIPE)
            n0=round(cuts[k]*FPS);n1=round(cuts[k+1]*FPS)
            for n in range(n0,n1):
                await pg.evaluate(f"render({n/FPS})")
                ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close();ff.wait()
            if ff.returncode==0: os.rename('tmp_'+out,out)
            print('klar',out,flush=True)
        await b.close()
asyncio.run(main())
