// Ola gigante (shader propio) y ciudad costera detallada. 1 unidad = 10 m
import * as Q from './tres.js'
import * as N from './mar.js'
const {T,cl,L,sm,rn,M,B,met,tx,lienzo,fbm}=Q,TAU=Math.PI*2
// ruido repetible: R suave, G crestas (espuma), B grano, A crestas finas
let _n;const ruido=()=>{if(_n)return _n;const c=lienzo(512,512,(u,v)=>[255*fbm(u*8,v*8,5,8),255*Math.pow(1-Math.abs(2*fbm(u*10+3,v*10,5,10)-1),3),255*fbm(u*32,v*32,3,32),255])[0];_n=tx(c,0,0);_n.generateMipmaps=true;_n.minFilter=T.LinearMipmapLinearFilter;return _n}
// seccion de la ola (z hacia la costa, y altura), en unidades de altura: espalda, cresta, labio, cara concava, pie
const PF=[[-2.4,-.02],[-1.35,.3],[-.62,.74],[-.2,.96],[.02,1],[.2,.965],[.315,.885],[.30,.80],[.17,.74],[.07,.6],[.05,.42],[.12,.24],[.29,.1],[.62,.02],[1.0,-.02]]
const VS=`uniform float t,H,z0;uniform vec2 P[15];uniform sampler2D n;varying vec3 w,N;varying vec2 q;varying float s,h;
vec2 cr(float u){float f=clamp(u,0.,.99999)*14.;int i=int(f);float k=f-float(i);vec2 a=P[max(i-1,0)],b=P[i],c=P[min(i+1,14)],d=P[min(i+2,14)];return .5*((2.*b)+(c-a)*k+(2.*a-5.*b+4.*c-d)*k*k+(3.*b-a-3.*c+d)*k*k*k);}
vec3 F(float x,float u){vec4 a=textureLod(n,vec2(x*.0016+.31,t*.004),2.),b=textureLod(n,vec2(x*.0065+.7,t*.013+.4),1.);float hh=H*(.8+.34*a.r+.13*(b.r-.5));vec2 p=cr(u);float lab=smoothstep(.28,.42,u)*(1.-smoothstep(.56,.68,u));p.x+=lab*(b.r-.5)*.34;p.y-=lab*lab*(b.r-.35)*.09;vec4 d=textureLod(n,vec2(x*.018,u*1.1-t*.06),0.);float rug=(d.r-.5)*(.028+.05*lab);return vec3(x,p.y*hh+rug*hh*.8,z0+p.x*hh*1.05+(a.r-.5)*26.+rug*hh);}
void main(){float x=position.x,u=position.y,e=.0035;vec3 a=F(x,u),b=F(x+.8,u),c=F(x,min(u+e,1.)),d=F(x,max(u-e,0.));N=normalize(cross(b-a,c-d));w=(modelMatrix*vec4(a,1.)).xyz;q=vec2(x,u);s=u;h=a.y/H;gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`
const FS=`uniform float t,H;uniform vec3 L,cS,cT,cN;uniform float nA,nB,br;uniform sampler2D n;varying vec3 w,N;varying vec2 q;varying float s,h;
vec3 sky(vec3 r){float k=clamp(r.y*1.5+.12,0.,1.);vec3 c=mix(cS,cT,pow(k,.55));float a=max(dot(r,L),0.);return c+vec3(1.,.72,.42)*(pow(a,9.)*.55+pow(a,220.)*5.);}
void main(){vec3 V=normalize(cameraPosition-w),nn=normalize(N);if(dot(nn,V)<0.)nn=-nn;
float ar=s*H*3.1;vec2 u=vec2(w.x*.021,ar*.0125+t*.085);vec2 wa=(texture2D(n,u*.45).rb-.5)*vec2(.16,.10);vec2 a=u+wa;
float e=.006;vec4 c0=texture2D(n,a*vec2(2.3,1.2));float hx=texture2D(n,a*vec2(2.3,1.2)+vec2(e,0.)).r-c0.r,hy=texture2D(n,a*vec2(2.3,1.2)+vec2(0.,e)).r-c0.r;vec4 d0=texture2D(n,a*vec2(8.,4.6)+.3);float gx=texture2D(n,a*vec2(8.,4.6)+vec2(.3+e,.3)).r-d0.r,gy=texture2D(n,a*vec2(8.,4.6)+vec2(.3,.3+e)).r-d0.r;
vec3 T=normalize(cross(vec3(0.,1.,0.01),nn)),B=cross(nn,T);vec3 m=normalize(nn-T*(hx*7.+gx*3.2)-B*(hy*7.+gy*3.2));
float lab=smoothstep(.29,.40,s)*(1.-smoothstep(.50,.585,s)),pie=smoothstep(.80,.93,s),esp=1.-smoothstep(.12,.33,s);
// espuma: hilos arrastrados hacia arriba + encaje fino
float hil=texture2D(n,vec2(a.x*3.1,a.y*.85)).g,enc=texture2D(n,a*vec2(5.2,4.)+wa*2.).g,gra=texture2D(n,a*vec2(19.,15.)).b;
float cu=.10+.30*smoothstep(.62,.95,h)*(1.-lab)+1.25*lab+1.05*pie+.18*esp+.30*(texture2D(n,u*.3+.6).r-.45)+smoothstep(1.,7.,w.z)*smoothstep(15.,3.,w.y)*1.15;
float fo=smoothstep(1.02,1.42,cu+hil*.95+enc*.42*(.4+cu)+gra*.18);fo=clamp(fo,0.,1.);
// agua
float fr=.02+.98*pow(1.-max(dot(m,V),0.),5.);vec3 r=reflect(-V,m);
float fin=smoothstep(.42,.98,h)*(1.-lab*.4);float tras=pow(max(dot(-V,L)*.5+.5,0.),1.5);
vec3 agua=mix(vec3(.004,.030,.040),vec3(.010,.115,.125),smoothstep(0.,.75,h));agua+=vec3(.03,.42,.36)*fin*fin*(.35+1.25*tras)*(.72+.75*c0.r);agua*=.72+.6*c0.r;
float som=mix(1.,.34,smoothstep(.50,.60,s)*(1.-smoothstep(.60,.80,s)));
vec3 col=agua*som+sky(r)*fr*.85*mix(.55,1.,som);
float di=max(dot(m,L)*.5+.5,0.);float vol=.55+.75*gra*(.5+hil);vec3 esC=mix(vec3(.30,.40,.47),vec3(1.06,.98,.90),di*di)*vol*1.15;esC*=mix(1.,.62,pie*(1.-gra))*mix(1.,.72,smoothstep(.47,.6,s)*(1.-pie));
col=mix(col,esC,fo*.96);
float f=smoothstep(nA,nB,distance(w,cameraPosition));col=mix(col,cN,f*.8);
gl_FragColor=vec4(col*br,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`
export function gigante(s,o={}){const nx=420,nv=210,A=[],I=[],W=o.ancho??330;for(let j=0;j<=nv;j++)for(let i=0;i<=nx;i++)A.push((i/nx-.5)*W,j/nv,0);for(let j=0;j<nv;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+nx+1;I.push(a,b,a+1,a+1,b,b+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(A,3));g.setIndex(I);
 const u={t:{value:0},H:{value:10},z0:{value:0},n:{value:ruido()},P:{value:PF.map(p=>new T.Vector2(...p))},L:{value:new T.Vector3(...(o.sol??[-.55,.30,-.78])).normalize()},cS:{value:new T.Color(o.hor??0xd9925a)},cT:{value:new T.Color(o.cen??0x33475c)},cN:{value:new T.Color(o.nie??0x9a8578)},nA:{value:o.nA??70},nB:{value:o.nB??330},br:{value:1}},m=new T.Mesh(g,new T.ShaderMaterial({uniforms:u,vertexShader:VS,fragmentShader:FS,side:2}));m.frustumCulled=false;s.add(m);
 // bruma arrancada de la cresta, estallido del pie y gotas
 const e=N.rocio(o.n??330,s),NG=5200,P=new Float32Array(NG*3),ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(P,3));const go=new T.Points(ge,new T.PointsMaterial({size:.42,map:Q.halo,transparent:true,depthWrite:false,color:0xfff4e6,opacity:.8}));go.frustumCulled=false;s.add(go);
 return(t,H,z0,k=1)=>{u.t.value=t;u.H.value=H;u.z0.value=z0;const an=o.vis??110,kk=cl(H/14)*k;
  e.forEach((p,i)=>{const x=(rn(i+3)-.5)*an+(o.cx??-4),q=(t*(.24+.2*rn(i+90))+rn(i))%1,b=i%5<2,v=rn(i+40),gi=(rn(i+7)-.5)*2+q*(v-.5)*1.4;b?Q.pon(p,x,.4+q*(2+5*v)*H/42,z0+H*(.52+.42*v)+q*5,(2.4+5.5*q)*(.55+.7*v)*Math.sqrt(H/42)*kk+.01,.62*(1-q)*cl(q*7)*kk,.98,.96,.95,gi):Q.pon(p,x,H*(.94+.05*v)+q*(3+6*v)*H/42,z0+H*.16-q*H*(.12+.3*v),(1.9+6.2*q)*(.5+.8*v)*Math.sqrt(H/42)*kk+.01,.5*(1-q)*cl(q*8)*kk,1.16,1.06,.98,gi)});
  for(let i=0;i<NG;i++){const q=(t*(.35+.4*rn(i+11))+rn(i+5000))%1,x=(rn(i+9000)-.5)*an*1.1+(o.cx??-4),v=rn(i+13000),w=rn(i+17000);if(i%2){P[i*3]=x;P[i*3+1]=H*(.9-.0*v)+(6*v*q-9*q*q)*H/42+1;P[i*3+2]=z0+H*(.30+.12*w)+q*(2+5*w)*H/42}else{P[i*3]=x+(w-.5)*6*q;P[i*3+1]=Math.max(0,(3+13*v)*q-13*q*q)*H/42;P[i*3+2]=z0+H*(.6+.35*w)+q*(3+7*w)*H/42}}ge.attributes.position.needsUpdate=true;go.material.opacity=.75*kk}}
// ---- ciudad
const facha=k=>{const W=1024,H=2048,c=document.createElement('canvas'),e=document.createElement('canvas'),r=document.createElement('canvas');for(const q of[c,e,r]){q.width=W;q.height=H}const g=c.getContext('2d'),E=e.getContext('2d'),R=r.getContext('2d'),nx=[20,16,14,18][k],ny=40,a=W/nx,b=H/ny,mu=['#2a3b48','#80868e','#93836f','#b3a992'][k];g.fillStyle=mu;g.fillRect(0,0,W,H);E.fillStyle='#000';E.fillRect(0,0,W,H);R.fillStyle=k?'#d8d8d8':'#707070';R.fillRect(0,0,W,H);
 for(let i=0;i<1400;i++){g.fillStyle=`rgba(${i%2?0:255},${i%2?0:250},${i%2?0:240},${.02+.03*rn(i)})`;g.fillRect(rn(i+1)*W,rn(i+2)*H,4+rn(i+3)*60,30+rn(i+4)*200)}
 for(let j=0;j<ny;j++){const piso=rn(j*7+k*91);for(let i=0;i<nx;i++){const z=rn(i*131+j*17+k*999),on=z>(piso>.86?.35:.80),mx=[.05,.12,.24,.2][k]*a,my=[.10,.3,.22,.14][k]*b,x=i*a+mx,y=j*b+my,w=a-2*mx,h=b-my-[.04,.1,.2,.14][k]*b,t=g.createLinearGradient(x,y,x+w*.4,y+h),d=18+26*rn(i*3+j*5);t.addColorStop(0,`rgb(${d+22},${d+40},${d+58})`);t.addColorStop(1,`rgb(${d*.5},${d*.75},${d})`);g.fillStyle=t;g.fillRect(x,y,w,h);R.fillStyle='#161616';R.fillRect(x,y,w,h);
  if(on){const q=.35+.65*rn(i*7+j*13),cw=rn(i+j*3)>.25?[255,196+30*q,118+50*q]:[205,226,255];E.fillStyle=`rgba(${cw},${q})`;E.fillRect(x,y,w,h);E.fillStyle='rgba(0,0,0,.55)';E.fillRect(x,y+h*.62,w,h*.38);if(rn(i*19+j)>.5)E.fillRect(x+w*(.1+.5*rn(i+j)),y+h*.3,w*.22,h*.7);g.fillStyle=`rgba(${cw},.28)`;g.fillRect(x,y,w,h)}
  g.fillStyle='rgba(0,0,0,.35)';g.fillRect(x,y,w,2.5);if(k==0){g.fillStyle='rgba(150,175,190,.35)';g.fillRect(i*a,j*b,2,b)}if(k==2){g.fillStyle='rgba(30,28,26,.8)';g.fillRect(x-4,y+h,w+8,4)}}
  if(k==1){g.fillStyle='rgba(225,228,230,.22)';g.fillRect(0,j*b+2,W,b*.12);g.fillStyle='rgba(0,0,0,.4)';g.fillRect(0,j*b+b*.26,W,3)}}
 if(k==3)for(let i=0;i<=nx;i++){g.fillStyle='rgba(235,225,205,.28)';g.fillRect(i*a-7,0,9,H);g.fillStyle='rgba(0,0,0,.35)';g.fillRect(i*a+3,0,4,H)}
 return new T.MeshStandardMaterial({map:tx(c),emissiveMap:tx(e),emissive:0xffffff,emissiveIntensity:1.05,roughnessMap:tx(r,0,0),roughness:1,metalness:k?.12:.5,envMapIntensity:k?.8:1.5})}
// derrumbe: al pasar la onda (radio gR desde gC) cada edificio cae; ct = centro del edificio
const derrumbe=(m,u)=>{m.onBeforeCompile=h=>{Object.assign(h.uniforms,u);h.vertexShader='attribute vec2 ct;uniform float gR,gM;uniform vec2 gC;varying float vK;\n'+h.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
vec2 dv=(modelMatrix*vec4(ct.x,0.,ct.y,1.)).xz-gC;float ds=length(dv),al=fract(sin(dot(ct,vec2(12.98,78.2)))*43758.5);float k=smoothstep(0.,8.+8.*al,gR-ds)*(1.-smoothstep(gM-5.,gM+5.,ds+6.*(al-.5)));vK=k;
vec3 q3=floor(position*1.7);float r1=fract(sin(dot(q3,vec3(127.1,311.7,74.7)))*43758.5),r2=fract(sin(dot(q3,vec3(269.5,183.3,246.1)))*43758.5);vec3 dl=transpose(mat3(modelMatrix))*vec3(dv.x,0.,dv.y)/max(ds,.1);
transformed.y*=mix(1.,mix(.06,.34,al*al)*(.55+.9*r1),k);transformed.xz+=dl.xz*position.y*k*(.16+.3*al)+(vec2(r1,r2)-.5)*k*1.3;`);h.fragmentShader='varying float vK;\n'+h.fragmentShader.replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance*=1.-smoothstep(0.,.25,vK);diffuseColor.rgb*=mix(1.,.45,vK);')};m.customProgramCacheKey=()=>'derrumbe'+m.type;return m}
export function ciudad(s,op={}){let cc=[0,0];const mt=[0,1,2,3].map(facha),te=new T.MeshStandardMaterial({color:0x3a3d40,roughness:.95,bumpMap:ruido(),bumpScale:.5}),os=met(0x24282b,.7,.4),pi=met(0x8b9094,.5,.5),G=new Map(),pon=(g,m,x=0,y=0,z=0,ry=0)=>{if(ry)g.rotateY(ry);g.translate(x,y,z);if(!G.has(m))G.set(m,[]);g.cc=cc;const gn=g.index?g.toNonIndexed():g;gn.cc=cc;G.get(m).push(gn)};
 const luces=[],caja=(w,h,d,m,x,y,z,sd)=>{const g=new T.BoxGeometry(w,h,d),u=g.attributes.uv,du=Math.floor(rn(sd)*20)/20,dv=Math.floor(rn(sd+1)*40)/40;for(let k=0;k<u.count;k++){const f=Math.floor(k/4),a=f<2?d:w;f==2||f==3?u.setXY(k,.01,.01):u.setXY(k,u.getX(k)*Math.max(2,Math.round(a/.36))/20+du,u.getY(k)*Math.max(2,Math.round(h/.36))/40+dv)}pon(g,m,x,y+h/2,z);const t=new T.BoxGeometry(w+.05,.16,d+.05);pon(t,te,x,y+h+.06,z)};
 for(let i=0;i<17;i++)for(let j=0;j<9;j++){const sd=i*53+j*197,X=(i-8)*4.7+(rn(sd)-.5)*.5,Z=4.2+j*4.7+(rn(sd+2)-.5)*.4,c=Math.exp(-Math.pow((i-8)/4.6,2)-Math.pow((j-3)/6,2));cc=[X,Z];let h=2.6+4*rn(sd+3)+23*c*Math.pow(rn(sd+4),1.5);if(i==9&&j==2)h=30;if(i==6&&j==1)h=23;if(i==11&&j==4)h=25;const m=mt[h>13?(rn(sd+5)>.45?0:rn(sd+6)>.5?1:3):1+Math.floor(rn(sd+5)*3)],w=2.5+.9*rn(sd+7),d=2.5+.9*rn(sd+8),ti=rn(sd+9);let top=h,tw=w,td=d;
  if(h>9&&ti<.45){caja(w,h*.55,d,m,X,0,Z,sd);caja(w*.8,h*.3,d*.8,m,X,h*.55,Z,sd+20);tw=w*.55;td=d*.55;caja(tw,h*.15,td,m,X,h*.85,Z,sd+30)}
  else if(h>13&&ti<.62){const g=new T.CylinderGeometry(w*.52,w*.52,h,40,1,true),u=g.attributes.uv;for(let k=0;k<u.count;k++)u.setXY(k,u.getX(k)*1.4,u.getY(k)*Math.round(h/.36)/40);pon(g,m,X,h/2,Z);pon(new T.CylinderGeometry(w*.54,w*.54,.2,40),te,X,h+.08,Z);tw=td=w*.6}
  else{caja(w,h,d,m,X,0,Z,sd);if(h>7){caja(w*1.12,1.5+rn(sd)*1.2,d*1.12,mt[1],X,0,Z,sd+40)}}
  // azoteas
  for(let k=0;k<4;k++)pon(new T.BoxGeometry(.25+.5*rn(sd+k+50),.2+.35*rn(sd+k+60),.25+.45*rn(sd+k+70)),k%2?pi:os,X+(rn(sd+k+80)-.5)*tw*.7,top+.28,Z+(rn(sd+k+90)-.5)*td*.7);
  if(h<12&&rn(sd+11)>.6){pon(new T.CylinderGeometry(.3,.3,.55,14),met(0x5a3f2c,.9,.05),X+tw*.2,top+.75,Z-td*.2);pon(new T.ConeGeometry(.34,.25,14),os,X+tw*.2,top+1.14,Z-td*.2)}
  if(h>17){const a=1.6+3*rn(sd+12);pon(new T.CylinderGeometry(.03,.09,a,8),os,X,top+a/2+.1,Z);luces.push([X,top+a+.15,Z,1,.12,.06,1.5])}}
 for(const[m,a]of G){let n=0;for(const g of a)n+=g.attributes.position.count;const p=new Float32Array(n*3),o=new Float32Array(n*3),u=new Float32Array(n*2),ct=new Float32Array(n*2);let k=0;for(const g of a){for(let i=0;i<g.attributes.position.count;i++){ct[(k+i)*2]=g.cc[0];ct[(k+i)*2+1]=g.cc[1]}p.set(g.attributes.position.array,k*3);o.set(g.attributes.normal.array,k*3);u.set(g.attributes.uv.array,k*2);k+=g.attributes.position.count}const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('normal',new T.BufferAttribute(o,3));g.setAttribute('uv',new T.BufferAttribute(u,2));const me=M(g,m);if(op.golpe){g.setAttribute('ct',new T.BufferAttribute(ct,2));derrumbe(m,op.golpe);me.customDepthMaterial=derrumbe(new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking}),op.golpe);me.frustumCulled=false}s.add(me)}
 // calles y muelle
 const cs=document.createElement('canvas');cs.width=cs.height=512;const x=cs.getContext('2d');x.fillStyle='#4b4c4c';x.fillRect(0,0,512,512);x.fillStyle='#1d1f21';x.fillRect(0,0,512,120);x.fillRect(0,0,120,512);x.fillStyle='#c9c3ae';for(let i=0;i<8;i++){x.fillRect(140+i*48,58,26,4);x.fillRect(58,140+i*48,4,26)}for(let i=0;i<7;i++){x.fillRect(126,8+i*16,14,8);x.fillRect(8+i*16,126,8,14)}for(let i=0;i<900;i++){x.fillStyle=`rgba(${i%2?0:200},${i%2?0:200},${i%2?0:190},.05)`;x.fillRect(rn(i)*512,rn(i+7)*512,6+20*rn(i+3),6+20*rn(i+5))}
 const mc=tx(cs,[1,1]),su=new T.PlaneGeometry(141,61.1);const us=su.attributes.uv;for(let k=0;k<4;k++)us.setXY(k,us.getX(k)*30,us.getY(k)*13);su.rotateX(-Math.PI/2);s.add(M(su,new T.MeshStandardMaterial({map:mc,roughness:.75}),-2.35+.55,.02,1.85+30.55-.55));s.add(B(170,1.6,62,met(0x6a6862,.95,.03),0,-.8,32.4));for(let i=0;i<60;i++)s.add(B(.12,.5,.12,os,-70+i*2.4,.25,1.7));
 // luces de calle, coches y balizas
 for(let i=0;i<18;i++)for(let k=0;k<26;k++){const X=(i-8)*4.7-2.35;luces.push([X+.75,.55,2.2+k*1.75,1,.62,.26,.62])}
 const nc=520,NL=luces.length+nc,P=new Float32Array(NL*3),C=new Float32Array(NL*3),ge=new T.BufferGeometry();ge.setAttribute('position',new T.BufferAttribute(P,3));ge.setAttribute('color',new T.BufferAttribute(C,3));luces.forEach((l,i)=>{P.set(l.slice(0,3),i*3);C.set([l[3]*l[6],l[4]*l[6],l[5]*l[6]],i*3)});const pu=new T.Points(ge,new T.PointsMaterial({size:.75,map:Q.halo,vertexColors:true,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false}));pu.frustumCulled=false;s.add(pu);
 const f=t=>{for(let i=0;i<nc;i++){const k=(luces.length+i)*3,a=i%2,l=Math.floor(rn(i+3)*(a?17:10)),v=(.5+rn(i+4))*1.6,d=i%4<2?1:-1;let q=(rn(i)*80+t*v*d)%80;if(q<0)q+=80;if(a){P[k]=(l-8)*4.7-2.35+d*.22;P[k+2]=2+q*.55}else{P[k]=q-40;P[k+2]=1.85+l*4.7+d*.22}P[k+1]=.16;const w=(d>0)==!!a;C[k]=.8;C[k+1]=w?.12:.74;C[k+2]=w?.05:.58}ge.attributes.position.needsUpdate=ge.attributes.color.needsUpdate=true;const b=.4+.6*(Math.sin(t*4)>.0);luces.forEach((l,i)=>{if(l[6]>1)C[i*3]=1.5*b})};f.pu=pu;f.mt=mt;return f}
