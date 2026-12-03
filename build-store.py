from pathlib import Path
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright
import base64
from zipfile import ZipFile, ZIP_DEFLATED

root=Path(__file__).resolve().parent
out=root/'store-assets'
out.mkdir(exist_ok=True)
im=Image.open('C:/Users/16704/AppData/Local/Temp/codex-clipboard-88e7b8de-e9d5-4185-87fe-4cffb70b2618.png').convert('RGB')
d=ImageDraw.Draw(im)
# Keep the real active tab and navigation; clear private tabs and bookmarks.
d.rectangle((2040,0,2300,73),fill=im.getpixel((1800,35)))
d.rectangle((0,158,im.width-1,224),fill=im.getpixel((1800,190)))
d.rectangle((1840,83,2485,153),fill=im.getpixel((1800,190)))
d.rectangle((2450,245,2558,330),fill=im.getpixel((2100,300)))
d.rectangle((995,1180,1610,1235),fill=im.getpixel((900,1200)))
d.rectangle((800,842,1760,975),fill=im.getpixel((700,900)))
# Remove the localized customize button without changing the page layout.
d.rectangle((2200,1410,im.width-1,im.height-1),fill=im.getpixel((2100,1300)))
d.rectangle((0,im.height-8,im.width-1,im.height-1),fill=im.getpixel((2100,1300)))
canvas=im.resize((1280,800),Image.Resampling.LANCZOS)
canvas.save(out/'screenshot-1-browser.png')
def embed(p): return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
logo=embed(root/'logo/logo128.png')
native=embed(out/'screenshot-1-browser.png')
css='''*{box-sizing:border-box}body{margin:0;color:#401620;font-family:Arial,sans-serif}h1{font-family:Georgia,serif;font-weight:normal}.intro{width:1280px;height:800px;padding:60px;background:#E5E8EB}.intro>img{float:right;width:112px}.eyebrow{font-size:12px;letter-spacing:3px}h1{font-size:58px;margin:22px 0}.sub{font-size:23px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:38px}.tile{height:180px;padding:28px;border-radius:20px;display:flex;flex-direction:column;justify-content:end}.tile b{font-size:26px}.tile span{margin-top:12px;font-size:16px}.foot{font-size:16px;margin-top:30px}.small{width:440px;height:280px;display:flex;align-items:center;justify-content:center;text-align:center;background:#E5E8EB}.small img{width:90px;height:90px}.small h1{font-size:34px;margin:12px 0}.small p{font-size:14px;margin:0 0 20px}.wide{width:1400px;height:560px;background:#E5E8EB;display:flex;align-items:center;gap:48px;padding:45px 50px}.copy{width:350px;flex-shrink:0}.copy img{width:105px}.copy h1{font-size:58px;line-height:1.05;margin:16px 0 24px}.copy p{font-size:19px;line-height:1.5}.screen{width:840px;max-height:470px;object-fit:contain;border-radius:0;box-shadow:none}'''
colors=[('Deep Wine','#401620','Window frame'),('Dusty Rose','#B88983','Toolbar & active tab'),('Blush White','#F5EBE8','Address bar & New Tab'),('Merlot Red','#8D3043','Accent palette')]
tiles=''.join(f'<div class="tile" style="background:{c};color:{'#FFFFFF' if c in ('#401620','#8D3043') else '#401620'}"><b>{n}</b><span>{c} · {role}</span></div>' for n,c,role in colors)
intro=f'<div class="intro"><img src="{logo}"><div class="eyebrow">A SOFT MOMENT FOR YOUR BROWSER</div><h1>Wine Whisper Theme</h1><div class="sub">Deep wine, dusty rose and a quiet blush-white canvas.</div><div class="grid">{tiles}</div><p class="foot">Native Chrome interface · Solid colors · No permissions required</p></div>'
small=f'<div class="small"><div><img src="{logo}"><h1>Wine Whisper</h1><p>A quiet shade of elegance.</p><div class="eyebrow">CHROME THEME</div></div></div>'
wide=f'<div class="wide"><div class="copy"><img src="{logo}"><h1>Wine<br>Whisper</h1><p>Deep wine. Dusty rose.<br>A quiet shade of elegance.</p><div class="eyebrow">CHROME THEME</div></div><img class="screen" src="{native}"></div>'
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=str(Path.home()/'AppData/Local/ms-playwright/chromium-1248/chrome-win64/chrome.exe'))
    page=browser.new_page(device_scale_factor=1)
    for name,w,h,body in [('screenshot-2-introduction',1280,800,intro),('promo-440x280',440,280,small),('promo-1400x560',1400,560,wide)]:
        page.set_viewport_size({'width':w,'height':h})
        page.set_content('<meta charset="utf-8"><style>'+css+'</style>'+body)
        page.evaluate('document.fonts.ready')
        page.screenshot(path=str(out/(name+'.png')))
        assert Image.open(out/(name+'.png')).size==(w,h)
    browser.close()
for upload in (False,True):
    target=root.parent.parent/('wine-whisper-theme-1.0.0'+('-upload' if upload else '')+'.zip')
    with ZipFile(target,'w',ZIP_DEFLATED) as z:
        for f in root.rglob('*'):
            if f.is_file() and (not upload or f.name=='manifest.json' or 'logo' in f.relative_to(root).parts):
                z.write(f,f.relative_to(root).as_posix())
    with ZipFile(target) as z: assert z.testzip() is None
print('Created 2 screenshots, 2 promo images and validated ZIP packages.')


