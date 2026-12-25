# Safari on macOS, with the same methods as wd.WD. Used when BROWSER=safari.
# Once per machine: sudo safaridriver --enable
import json,os,re,subprocess,sys,time
import wd
class WD(wd.WD):
    def __init__(s,port,w=500,h=860,env={}):
        s.p=port;s.pids_={}
        s.d=subprocess.Popen(['safaridriver','-p',str(port)]);time.sleep(2)
        c={'browserName':'Safari'}
        s.old={p for p,k in s.pids().items() if k=='web'}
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
    # phys_footprint, the figure iOS compares with its per-process limit
    def mem(s):
        o={}
        for p,k in s.pids().items():
            t=subprocess.run(['sudo','footprint','-p',p],capture_output=True,text=True).stdout
            m=re.search(r'[Ff]ootprint:\s*([\d.]+)\s*(KB|MB|GB)',t)
            if m:o[k+p]=round(float(m[1])*{'KB':1/1024,'MB':1,'GB':1024}[m[2]])
        return {k:v for k,v in o.items() if v>25 and k.lstrip('webgpu') not in s.old}
    def total(s):o=s.mem();return {**o,'合計':sum(o.values())}
    # CPU seconds used so far by the page's process and the GPU process
    def cpu(s):
        o={}
        for l in subprocess.run(['ps','-axo','pid=,time='],capture_output=True,text=True).stdout.splitlines():
            p,t=l.split();k=s.pids_.get(p)
            if k and p not in s.old:o[k]=o.get(k,0)+sum(float(x)*60**i for i,x in enumerate(t.split(':')[::-1]))
        return o
    def go(s,u):super().go(u);s.pids_=s.pids()
    def end(s):
        try:s.c('DELETE','')
        except Exception as e:print('end',e)
        s.d.terminate()
