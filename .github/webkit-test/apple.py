# macOS 的 Safari，方法和 wd.WD 相同。設定 BROWSER=safari 時使用。
# 每台機器先執行一次：sudo safaridriver --enable
import json,os,re,subprocess,sys,time
import wd
class WD(wd.WD):
    def __init__(s,port,w=500,h=860,env={}):
        s.p=port;s.pids_={}
        s.d=subprocess.Popen(['safaridriver','-p',str(port)]);time.sleep(2)
        c={'browserName':'Safari'}
        for n in range(3):
            try:r=s.q('POST','/session',{'capabilities':{'alwaysMatch':c}});break
            except Exception as e:
                print('session',n,e,flush=True);time.sleep(5)
                if n==2:raise
        s.id=r['sessionId'];s.caps=r['capabilities']
        s.c('POST','/timeouts',{'script':50000,'pageLoad':50000})
        s.c('POST','/window/rect',{'x':0,'y':0,'width':w,'height':h})
    def pids(s):
        o={}
        for l in subprocess.run(['ps','-axo','pid=,command='],capture_output=True,text=True).stdout.splitlines():
            m=re.match(r'\s*(\d+) (.*)',l)
            if m and re.search(r'com\.apple\.WebKit\.(WebContent|GPU)',m[2]):
                o[m[1]]='gpu' if 'WebKit.GPU' in m[2] else 'web'
        return o
    # phys_footprint，iOS 和每個程序的上限比較時用的數字。只算這個頁面的程序和 GPU 程序
    def mem(s):
        o={}
        for p,k in s.pids_.items():
            t=subprocess.run(['sudo','footprint','-p',p],capture_output=True,text=True);m=re.search(r'[Ff]ootprint:\s*([\d.]+)\s*(KB|MB|GB)',t.stdout)
            if m:o[k+p]=round(float(m[1])*{'KB':1/1024,'MB':1,'GB':1024}[m[2]])
            else:print('讀不到 footprint',k,p,(t.stdout+t.stderr)[:200],flush=True)
        return o
    def total(s):o=s.mem();return {**o,'合計':sum(o.values())}
    # 到目前為止用掉的 CPU 秒數
    def times(s):
        o={}
        for l in subprocess.run(['ps','-axo','pid=,time='],capture_output=True,text=True).stdout.splitlines():
            p,t=l.split();o[p]=sum(float(x)*60**i for i,x in enumerate(t.split(':')[::-1]))
        return o
    def cpu(s):
        t=s.times();o={}
        for p,k in s.pids_.items():o[k]=o.get(k,0)+t.get(p,0)
        return o
    # Safari 會先開好備用程序再拿來用，不能靠「新出現的程序」找。讓頁面忙 0.6 秒，CPU 增加最多的就是它
    def go(s,u):
        super().go(u);a=s.times();s.js('const t=performance.now();while(performance.now()-t<600);');b=s.times();P=s.pids()
        w=max((p for p in P if P[p]=='web'),key=lambda p:b.get(p,0)-a.get(p,0),default=None)
        s.pids_={p:k for p,k in P.items() if k=='gpu' or p==w}
        if 'gpu' not in P.values():
            l=subprocess.run(['ps','-axo','pid=,time=,command='],capture_output=True,text=True).stdout.splitlines()
            print('沒有找到 GPU 程序；相關程序：',[x.strip()[:150] for x in l if re.search(r'webkit|safari|gpu',x,re.I)][:25],flush=True)
    def end(s):
        try:s.c('DELETE','')
        except Exception as e:print('end',e)
        s.d.terminate()
