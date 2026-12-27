// Hitungan kecil yang dipakai di mana-mana. Semua waktu dalam detik.
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,u)=>a+(b-a)*u;
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};            // halus 0->1 antara a dan b
export const pc=(a,b,x)=>clamp((x-a)/(b-a));                                    // lurus 0->1
export const back=x=>{x=clamp(x);const c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
export const pop=(t,a,b=1e9)=>t<a?.001:Math.max(.001,back((t-a)/.35)*(1-ss(b-.2,b,t))); // muncul memantul di a, hilang di b
export const kf=(t,k)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(t<k[i][0])return lerp(k[i-1][1],k[i][1],ss(k[i-1][0],k[i][0],t));return k.at(-1)[1]};
export const rng=(s=7)=>{s=(s*7919+13)%2147483646+1;const r=()=>{s=s*16807%2147483647;return s/2147483647};r.a=(a,b)=>a+(b-a)*r();return r};
export const NOISE=`
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),
mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fbm(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=p*2.03+7.1;a*=.5;}return s;}`;
