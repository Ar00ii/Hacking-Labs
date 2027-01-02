// TROZO=a,b -> solo esos segundos, sin audio, en $OUT/trozo.mp4
// node render.js <carpeta> [t1,t2,...]  -> con tiempos: capturas; sin ellos: video final
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),path=require('path'),os=require('os')
const d=path.resolve(process.argv[2]),shots=process.argv[3],out=process.env.OUT||os.tmpdir(),FPS=+(process.env.FPS||30)
const T=JSON.parse(fs.readFileSync(d+'/tiempos.json')),CL=fs.existsSync(d+'/clips.json')?JSON.parse(fs.readFileSync(d+'/clips.json')):[]
const http=require('http').createServer((q,r)=>{const f=path.join(path.dirname(d),decodeURIComponent(q.url));fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':f.endsWith('html')?'text/html':f.endsWith('jpg')?'image/jpeg':f.endsWith('js')?'text/javascript':'font/woff2'});r.end(b)})})
;(async()=>{await new Promise(r=>http.listen(0,'127.0.0.1',r));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']})
const pg=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto(`http://127.0.0.1:${http.address().port}/${path.basename(d)}/escena.html`);await p.evaluate(([a,c])=>init(a,c),[T,CL]);return p}
if(shots){const p=await pg();for(const t of shots.split(','))fs.writeFileSync(`${out}/s_${(+t).toFixed(1).padStart(4,'0')}.jpg`,Buffer.from(await p.evaluate(t=>frame(t),+t),'base64'))}
else{const TR=(process.env.TROZO||'').split(',').map(Number),I0=TR[1]?Math.round(TR[0]*FPS):0,N=TR[1]?Math.round(TR[1]*FPS)-I0:Math.floor(T.total*FPS),W=4,fs_=[];await Promise.all([...Array(W).keys()].map(async w=>{const p=await pg(),a=I0+Math.floor(N*w/W),z=I0+Math.floor(N*(w+1)/W),f=`${out}/parte${w}.mp4`;fs_[w]=f
const e=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-threads','1',f],{stdio:['pipe','inherit','inherit']})
for(let i=a;i<z;i++)if(!e.stdin.write(Buffer.from(await p.evaluate(t=>frame(t),i/FPS),'base64')))await new Promise(r=>e.stdin.once('drain',r))
e.stdin.end();await new Promise((r,j)=>e.on('close',c=>c?j(c):r()))}))
fs.writeFileSync(out+'/l.txt',fs_.map(f=>`file '${f}'`).join('\n'))
if(TR[1])execFileSync('ffmpeg',['-y','-v','error','-f','concat','-safe','0','-i',out+'/l.txt','-c','copy',out+'/trozo.mp4'])
else execFileSync('ffmpeg',['-y','-v','error','-f','concat','-safe','0','-i',out+'/l.txt','-i',d+'/audio.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',d+'/'+path.basename(d)+'.mp4'])}
await b.close();http.close()})().catch(e=>{console.error(e);process.exit(1)})
