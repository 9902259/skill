# 耐久測試：連滑好幾遍，看有沒有當掉、記憶體是否一直增加。soak.py 連接埠 頁面 [遍數]
# 頁面放在跨來源的 iframe 裡（和預覽相同）；FRAME=0 直接開。SPEED=每秒幾個螢幕（預設 1.4）
# 記憶體只在每頁之間讀：滑動途中一直執行 footprint 會讓 Safari 停住，畫面不動，結果無效
import sys,time,os
S=bool(os.environ.get('BROWSER'))
if S:from apple import WD
else:from wd import WD
port,page=int(sys.argv[1]),sys.argv[2];N=int(sys.argv[3]) if len(sys.argv)>3 else 3;V=float(os.environ.get('SPEED',1.4));W=os.environ.get('WORK','/tmp/mag-work')
F='''const [v,end]=arguments;const f=[];let t0=0,l=0,a=scrollY;requestAnimationFrame(function k(t){if(!t0)t0=t;else f.push(t-l);l=t;const y=end>a?Math.min(end,a+(t-t0)*v):end;scrollTo({top:y,behavior:"instant"});y<end&&t-t0<45000?requestAnimationFrame(k):done([Math.round(scrollY),f.length,Math.round(Math.max(0,...f)),f.length?Math.round(1000*f.length/(l-t0)):0])})'''
d=WD(port);bad=0
def web():return set(d.mem()) if not S else {k for k in d.pids() }
try:
    u='http://localhost:8099/%s.html'%page
    if os.environ.get('FRAME','1')=='1':
        open(W+'/host/frame-%s.html'%page,'w').write('<!doctype html><meta name=viewport content="width=device-width"><style>html,body{margin:0;height:100%%;overflow:hidden}iframe{border:0;width:100%%;height:100%%;display:block}</style><iframe src="%s"></iframe>'%u)
        d.go('http://127.0.0.1:8099/frame-%s.html'%page);time.sleep(4);d.c('POST','/frame',{'id':0})
    else:d.go(u);time.sleep(4)
    i=d.js('return [innerWidth,innerHeight,devicePixelRatio,window.top!==window,document.visibilityState,matchMedia("(prefers-reduced-motion: reduce)").matches]');vh=i[1];m0=d.total()['合計'];print(page,'視窗',i,'載入後 %d MB'%m0,flush=True)
    E=d.js('return [...document.querySelectorAll(".gap")].map(g=>Math.round(g.getBoundingClientRect().top+scrollY+g.offsetHeight)).concat(document.documentElement.scrollHeight-innerHeight)')
    print('  減少動態 %s，翻頁間隔 %s'%(i[5],d.js('return [...document.querySelectorAll(".gap")].slice(0,3).map(g=>g.offsetHeight)')),flush=True)
    if len(set(E))<12:raise RuntimeError('量測無效：翻頁間隔沒有高度，頁面是減少動態的版本 %s'%E[:4])
    a=d.cpu();time.sleep(8);b=d.cpu();time.sleep(8);print('  封面靜止 CPU',{k:round((b[k]-a[k])*12.5) for k in b},'% 之後',{k:round((d.cpu()[k]-b[k])*12.5) for k in b},flush=True)
    for n in range(N):
        M=[];P=[];fps=[];worst=0;c=d.cpu();t=time.time()
        for y in E:
            r=d.ajs(F,vh*V/1000,y);fps.append(r[3]);worst=max(worst,r[2])
            P.append(d.js('return [...document.querySelectorAll("#magView img[src]")].filter(e=>!e.closest("#listView")&&e.complete&&e.naturalWidth).length'));M.append(d.total()['合計'])
            if abs(r[0]-y)>3:print('  沒有滑到位',r,y);bad=1
        c2=d.cpu();w=time.time()-t
        print('  第 %d 遍 MB %s 照片 %s fps %s 最長 %d ms CPU %s'%(n+1,M,P,fps,worst,{k:round((c2[k]-c[k])/w*100) for k in c}),flush=True)
        if not max(P) or min(fps[:-1])<5:bad=1;print('  量測無效：沒有照片，或有一段沒有畫格',flush=True)
        d.js('scrollTo({top:0,behavior:"instant"})');time.sleep(1.5)
    if d.js('return document.querySelectorAll(".pg").length')<12:bad=1
    print('  結果',page,'量測無效或沒有滑到底' if bad else '沒有當掉，%d 遍都滑到底'%N,flush=True)
except Exception as e:bad=1;print('  結果',page,'當掉或失去連線',repr(e)[:300],flush=True)
finally:d.end()
sys.exit(bad)
