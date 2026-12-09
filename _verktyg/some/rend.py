import sys,subprocess,threading,http.server,functools,pathlib,shutil
from playwright.sync_api import sync_playwright
th=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else "full"
R=pathlib.Path(__file__).resolve().parent;(R/"ut").mkdir(exist_ok=True);fr=R/f"frames_{th}";shutil.rmtree(fr,ignore_errors=True);fr.mkdir()
srv=http.server.ThreadingHTTPServer(("127.0.0.1",8799),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(R)))
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    b=pw.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={"width":1080,"height":1920});errs=[];pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append(m.text) if m.type=="error" else None)
    pg.goto(f"http://127.0.0.1:8799/v3d.html?t={th}");pg.wait_for_function("window.ready===true",timeout=60000)
    ts=[1,3.6,6,10.8] if mode=="test" else [i/30 for i in range(0,12*30+15)]
    for i,t in enumerate(ts):
        pg.evaluate(f"renderAt({t})");pg.screenshot(path=str(fr/f"{i:04d}.jpg"),type="jpeg",quality=92)
    print("errs",errs[:5])
srv.shutdown()
if mode!="test":
    subprocess.run(["ffmpeg","-y","-loglevel","error","-framerate","30","-i",str(fr/"%04d.jpg"),"-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",str(R/f"ut/video_{th}.mp4")],check=True)
    print("ok")
