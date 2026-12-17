const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const a=parseInt(process.argv[2]),b=parseInt(process.argv[3]);
 const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files']});
 const p=await br.newPage({viewport:{width:1280,height:720}});await p.goto('file:///home/claude/tuto2/film.html');await p.waitForTimeout(1500);
 for(let i=a;i<b;i++){await p.evaluate(t=>setT(t),i/30);await p.screenshot({path:`fr/f${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
 await br.close();})();
