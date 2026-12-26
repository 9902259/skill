import json,urllib.request,subprocess,time,os,sys,base64
class WD:
    def __init__(s,port,w=420,h=912,env={}):
        s.p=port;Z=int(os.environ.get('SCALE',1));e=dict(os.environ,DISPLAY=':%d'%port,WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS='1',GDK_BACKEND='x11',NO_AT_BRIDGE='1',GDK_SCALE=str(Z),**({} if os.environ.get('GPU') else {'WEBKIT_SKIA_ENABLE_CPU_RENDERING':'1'}),no_proxy='*',**env)
        for k in('http_proxy','https_proxy','HTTP_PROXY','HTTPS_PROXY','ALL_PROXY'):e.pop(k,None)
        s.x=subprocess.Popen(['Xvfb',':%d'%port,'-screen','0','%dx%dx24'%(1400*Z,1000*Z)],stderr=subprocess.DEVNULL);time.sleep(.6)
        s.d=subprocess.Popen(['dbus-run-session','WebKitWebDriver','--port=%d'%port],env=e,stdout=subprocess.DEVNULL,stderr=open(os.environ.get('WORK','/tmp/mag-work')+'/wk/err%d'%port,'w'));time.sleep(.8)
        r=s.q('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']+(['--dark-mode'] if os.environ.get('DARK') else [])}}}})
        s.id=r['sessionId'];s.caps=r['capabilities']
        s.c('POST','/timeouts',{'script':50000,'pageLoad':40000});s.c('POST','/window/rect',{'width':w,'height':h})
    def q(s,m,u,b=None):
        r=urllib.request.Request('http://127.0.0.1:%d%s'%(s.p,u),method=m,data=json.dumps(b).encode() if b is not None else None)
        op=urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:return json.load(op.open(r,timeout=58))['value']
        except urllib.error.HTTPError as e:raise RuntimeError(e.read()[:400])
    def c(s,m,u,b=None):return s.q(m,'/session/'+s.id+u,b)
    def go(s,u):s.c('POST','/url',{'url':u})
    def js(s,code,*a):return s.c('POST','/execute/sync',{'script':code,'args':list(a)})
    def ajs(s,code,*a):return s.c('POST','/execute/async',{'script':'const done=arguments[arguments.length-1];'+code,'args':list(a)})
    def shot(s,f):open(f,'wb').write(base64.b64decode(s.c('GET','/screenshot')))
    # 只有網頁程序（WebKitWebProcess）的 RssAnon：不含檔案映射、共享記憶體和其他程序，所以不是整頁的總用量
    def mem(s):
        out={}
        for p in os.listdir('/proc'):
            if p.isdigit():
                try:
                    c=open('/proc/%s/cmdline'%p).read()
                    if 'WebKitWebProcess' in c and ('DISPLAY=:%d\0'%s.p) in open('/proc/%s/environ'%p).read():
                        out[p]=int([l for l in open('/proc/%s/status'%p) if l.startswith('RssAnon')][0].split()[1])//1024
                except Exception:pass
        return out
    # 這個瀏覽器所有程序的 Pss 合計：含檔案映射，共享記憶體按使用的程序數平分，不會重複計算
    def total(s):
        o={}
        for p in os.listdir('/proc'):
            if p.isdigit():
                try:
                    if ('DISPLAY=:%d\0'%s.p) in open('/proc/%s/environ'%p).read():
                        n=open('/proc/%s/comm'%p).read().strip();v=int([l for l in open('/proc/%s/smaps_rollup'%p) if l.startswith('Pss:')][0].split()[1])/1024
                        if v>5:o[n]=round(o.get(n,0)+v)
                except Exception:pass
        o['合計']=sum(o.values());return o
    # 網頁程序到目前為止用掉的 CPU 秒數，主執行緒分開算
    def cpu(s):
        o={'main':0,'other threads':0}
        for p in s.mem():
            for t in os.listdir('/proc/%s/task'%p):
                f=open('/proc/%s/task/%s/stat'%(p,t)).read().rsplit(')',1)[1].split();o['main' if t==p else 'other threads']+=(int(f[11])+int(f[12]))/100
        return o
    def end(s):
        try:s.c('DELETE','')
        except Exception as e:print('end',e)
        s.d.terminate();s.x.terminate()
