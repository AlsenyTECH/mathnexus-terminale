# Rendu d une étape sur téléphone (430 px) : moteur construire --dossier plateforme/X --sortie /tmp/site ; python3 telephone.py "Titre h4 de la première partie". Sort /tmp/e2.png (replié) et /tmp/eo2.png (déplié).
import subprocess,time,re,sys
TI=sys.argv[1]
from playwright.sync_api import sync_playwright
s=subprocess.Popen(["python3","-m","http.server","8127","-d","/tmp/site"],stdout=-3,stderr=-3);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=b.new_page(viewport={"width":430,"height":900})
    for m in range(1,7):
        pg.goto(f"http://localhost:8127/module-{m}.html");pg.wait_for_timeout(1500)
        if TI in pg.content(): print("module",m);break
    r=pg.evaluate("""async(T)=>{const h=[...document.querySelectorAll('h4')].find(e=>e.textContent.trim()===T);let P=h.closest('.panneau'), L=[...P.parentElement.querySelectorAll('.panneau')];
      document.querySelectorAll('.tex2jax_ignore').forEach(e=>e.classList.remove('tex2jax_ignore'));
      const c=document.createElement('div');c.id='tv';c.style.cssText='background:#fff;width:410px;padding:8px';L.forEach(e=>{e.hidden=false;e.style.display='block'});c.append(...L);
      [...document.body.children].forEach(e=>{if(!/MJX/.test(e.id)&&!e.querySelector('#MJX-SVG-global-cache')&&e.tagName!='svg')e.style.display='none'});document.body.append(c);await MathJax.typesetPromise();
      const vis=L.map(e=>e.innerText.split(/\\s+/).length), H=L.map(e=>e.scrollHeight);
      c.querySelectorAll('details').forEach(d=>d.open=true);await MathJax.typesetPromise();
      const larg=[...c.querySelectorAll('p,.retenir,.copie')].filter(e=>e.scrollWidth>e.clientWidth+3&&e.clientWidth>0).map(e=>e.innerText.slice(0,60));
      const err=c.querySelectorAll('mjx-merror').length;
      const brut=[...c.querySelectorAll('p')].filter(e=>/\\\\\\(/.test(e.innerText)).length;
      c.querySelectorAll('details').forEach(d=>d.open=false);
      return {n:L.length,motsVisibles:vis,H,larg,err,brut}}""",TI);print(r)
    pg.query_selector('#tv').screenshot(path='/tmp/e.png')
    pg.evaluate("document.querySelectorAll('#tv details').forEach(d=>d.open=true)"); pg.wait_for_timeout(500); pg.query_selector('#tv').screenshot(path='/tmp/eo.png')
    b.close()
s.kill()
from PIL import Image
for n in ('e','eo'):
    im=Image.open(f'/tmp/{n}.png').convert('RGB');W,H=im.size;h=2300;k=-(-H//h);print(n,im.size,k);k=min(k,8)
    c=Image.new('RGB',(W*k+10*k,h),'grey')
    for i in range(k): c.paste(im.crop((0,i*h,W,min(H,(i+1)*h))),(i*(W+10),0))
    c.save(f'/tmp/{n}2.png')
