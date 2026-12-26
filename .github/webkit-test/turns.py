# 每一頁內容和每次翻頁的幀率，先往下再往上：turns.py 連接埠 頁面 [css]
# 環境變數 GPU=1 會改用（軟體模擬的）GPU 繪圖，不用 CPU
import sys,time,os
if os.environ.get('BROWSER'):from apple import WD
else:from wd import WD
port,page=int(sys.argv[1]),sys.argv[2];css=sys.argv[3] if len(sys.argv)>3 else ''
F='''const [A,B,ms]=arguments;const f=[];let t0=0,l=0;requestAnimationFrame(function k(t){if(!t0){t0=l=t}else{f.push(t-l);l=t}const p=Math.min(1,(t-t0)/ms);scrollTo({top:A+(B-A)*p,behavior:"instant"});if(p<1)requestAnimationFrame(k);else{f.sort((a,b)=>a-b);done([Math.round(f.length/(t-t0)*1000),Math.round(f[Math.floor(f.length*.95)]),Math.round(f.at(-1))])}})'''
d=WD(port)
try:
    d.go('http://127.0.0.1:8099/%s.html'%page);time.sleep(4)
    print(page,d.js('return [navigator.userAgent.slice(-60),innerWidth,innerHeight,devicePixelRatio,typeof ViewTimeline,CSS.supports("animation-timeline","view()"),["requestIdleCallback","scheduler","ImageDecoder"].filter(k=>k in window)].join(" ")'),'MB after load',d.mem(),'所有程序',d.total())
    if css:d.js('const s=document.createElement("style");s.textContent=arguments[0];document.head.append(s)',css);time.sleep(.5)
    T=d.js('return [...document.querySelectorAll(".gap")].map(g=>[Math.round(g.getBoundingClientRect().top+scrollY),g.offsetHeight,innerHeight])')
    if not all(h for t,h,v in T):raise SystemExit('量測無效：翻頁間隔沒有高度（系統開著減少動態？）')
    segs=[];y=0
    for t,h,v in T:segs+=[('body',y,t-v),('turn',t-v,t+h)];y=t+h
    c=d.cpu();w=time.time()
    for name,S in(('down',segs),('up',[(k,b,a) for k,a,b in segs[::-1]])):
        o={'body':[],'turn':[]}
        for k,a,b in S:
            if abs(b-a)>100:o[k].append(d.ajs(F,a,b,900));time.sleep(float(os.environ.get('PAUSE','0')))
        for k in o:print(page,name,k.ljust(4),'fps',[r[0] for r in o[k]],'worst frame ms',max(r[2] for r in o[k]),flush=True)
    c2=d.cpu();w=time.time()-w;print(page,'CPU, % of one core',{k:round((v-c.get(k,0))/w*100) for k,v in c2.items()})
    print(page,'MB at the end',d.mem(),'所有程序',d.total())
finally:d.end()
