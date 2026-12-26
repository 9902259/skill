# 找出真正洩漏的東西（macOS Safari 最準）：leak.py 連接埠 頁面 遍數 模式…
# 模式：orig、頁面內建的 nophoto plain still small lean、novt（不用 ViewTimeline）、css:規則
# 每種模式開新的瀏覽器連滑幾遍，印出每遍結束的 MB、停 10 秒後、模擬記憶體不足後的 MB，以及增加最多的類別
import sys,time,os,re,subprocess
S=bool(os.environ.get('BROWSER'))
if S:from apple import WD
else:from wd import WD
port,page,N=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]);V=float(os.environ.get('SPEED',1.4));W=os.environ.get('WORK','/tmp/mag-work')
F='''const [v,end]=arguments;let t0=0,n=0,a=scrollY;requestAnimationFrame(function k(t){t0=t0||t;n++;const y=Math.min(end,a+(t-t0)*v);scrollTo({top:y,behavior:"instant"});y<end&&t-t0<45000?requestAnimationFrame(k):done([Math.round(scrollY),n])})'''
def cats(d):
    if not S:return {}
    o={}
    for p in d.pids_:
        t=subprocess.run(['sudo','footprint','-p',p],capture_output=True,text=True).stdout
        for m in re.finditer(r'^\s*([\d.]+) (B|KB|MB|GB)\s+[\d.]+ \w+\s+[\d.]+ \w+\s+\d+\s+(.+?)\s*$',t,re.M):o[m[3]]=o.get(m[3],0)+float(m[1])*{'B':1/1048576,'KB':1/1024,'MB':1,'GB':1024}[m[2]]
    return o
fail=0
for n,m in enumerate(sys.argv[4:]):
    d=None
    try:
        d=WD(port+n);src=open(W+'/host/%s.html'%page,encoding='utf8').read();i=src.index('<head')+src[src.index('<head'):].index('>')+1
        add='<script>localStorage.setItem("mag-try",\'%s\')</script>'%('{"m":"%s"}'%m if m in('nophoto','plain','still','small','lean') else '{}')
        if m=='novt':add+='<script>delete window.ViewTimeline;window.ViewTimeline=undefined</script>'
        if m.startswith('css:'):add+='<style>%s</style>'%m[4:]
        open(W+'/host/leak%d.html'%(port+n),'w',encoding='utf8').write(src[:i]+add+src[i:])
        d.go('http://127.0.0.1:8099/leak%d.html'%(port+n));time.sleep(5);vh,H=d.js('return [innerHeight,document.documentElement.scrollHeight-innerHeight]');mb=lambda:sum(d.mem().values())
        gaps=d.js('return [...document.querySelectorAll(".gap")].map(e=>e.offsetHeight)')
        if m!='plain' and (len(gaps)<12 or not all(gaps)):raise RuntimeError('量測無效：頁面沒有翻頁 %s'%gaps[:3])
        L=[mb()];c0=cats(d);fr=0
        for k in range(N):
            r=d.ajs(F,vh*V/1000,H)
            if r[0]<H-2:r2=d.ajs(F,vh*V/1000,H);r=[r2[0],r[1]+r2[1]]
            fr=max(fr,r[1]);ok=r[0]>H-900 and r[1]>300;L.append(mb());d.js('scrollTo({top:0,behavior:"instant"})');time.sleep(1.5)
        time.sleep(10);a=mb();c1=cats(d);b=None
        if S:subprocess.run(['sudo','memory_pressure','-S','-l','critical'],capture_output=True,timeout=20);time.sleep(6);b=mb()
        g=sorted(((round(c1[k]-c0.get(k,0),1),k) for k in c1),reverse=True)[:5]
        print('%-22s 每遍 %s｜停 10 秒 %s｜記憶體不足後 %s｜%s%s'%(m[:22],L,a,b,g,'' if ok else ' 量測無效 %s/%s 畫格 %s'%(r[0],H,fr)),flush=True)
    except Exception as e:fail=1;print(m,'失敗',repr(e)[:300],flush=True)
    finally:
        if d:d.end()
sys.exit(fail)
