import asyncio,os,requests
from playwright.async_api import async_playwright
U='https://can-art99.github.io/album/'
os.makedirs('out/photos',exist_ok=True)
async def scroll(pg,el=None,step=500,n=40,w=250):
  for _ in range(n):
    if el: await pg.evaluate(f"(()=>{{const e=document.querySelector('{el}');if(e)e.scrollBy(0,{step})}})()")
    else: await pg.evaluate(f"scrollBy(0,{step})")
    await pg.wait_for_timeout(w)
async def main():
 async with async_playwright() as p:
  b=await p.chromium.launch()
  for lang in ('tr',):
    c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,locale='tr-TR',service_workers='block',record_har_path='out/site.har',record_har_content='embed')
    pg=await c.new_page()
    await pg.goto(U);await pg.wait_for_timeout(6000)
    await scroll(pg,'#intro',400,12,300)
    await pg.evaluate("localStorage.setItem('album-intro','1')")
    await pg.goto(U);await pg.wait_for_timeout(4000);await scroll(pg,None,400,15,250)
    for a in ['filmler','diziler','iller','sehirler','kitaplar','yemekler','tatlilar','oyunlar']:
      await pg.goto(U+'#a-'+a);await pg.wait_for_timeout(2500);await scroll(pg,None,500,30,200)
    await pg.goto(U+'#istatistik');await pg.wait_for_timeout(1500)
    await pg.goto(U+'#profil');await pg.wait_for_timeout(1500)
    await pg.goto(U+'#avatar');await pg.wait_for_timeout(1500)
    await c.close()
  await b.close()
asyncio.run(main())
H={'User-Agent':'AlbumVideoBot/1.0 (https://github.com/can-art99/album)'}
k=0
for q in ['latte art','cappuccino cup','coffee shop interior','espresso cup','cafe Kadıköy','turkish coffee cup']:
  try:
    r=requests.get('https://commons.wikimedia.org/w/api.php',params={'action':'query','generator':'search','gsrsearch':'filetype:bitmap '+q,'gsrnamespace':6,'gsrlimit':6,'prop':'imageinfo','iiprop':'url|extmetadata','iiurlwidth':900,'format':'json'},headers=H,timeout=30).json()
    for pgid,pp in (r.get('query',{}).get('pages',{}) or {}).items():
      ii=pp['imageinfo'][0];u=ii.get('thumburl')
      if not u:continue
      lic=ii.get('extmetadata',{}).get('LicenseShortName',{}).get('value','');art=ii.get('extmetadata',{}).get('Artist',{}).get('value','')
      d=requests.get(u,headers=H,timeout=30).content
      k+=1;open(f'out/photos/{k:02d}.jpg','wb').write(d)
      open('out/photos/credits.txt','a').write(f"{k:02d}\t{pp['title']}\t{lic}\t{art[:120]}\t{q}\n")
  except Exception as e:print('err',q,e)
print('photos',k,'har',os.path.getsize('out/site.har'))
