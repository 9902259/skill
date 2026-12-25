# memory along the whole page: mem.py port page [css]   (not affected by load, runs can go side by side)
import sys,time,os
if os.environ.get('BROWSER'):from apple import WD
else:from wd import WD
port,page=int(sys.argv[1]),sys.argv[2];css=sys.argv[3] if len(sys.argv)>3 else ''
d=WD(port);T='const [A,B,ms]=arguments;let t0=0;requestAnimationFrame(function k(t){t0=t0||t;const p=Math.min(1,(t-t0)/ms);scrollTo({top:A+(B-A)*p,behavior:"instant"});p<1?requestAnimationFrame(k):done(1)})'
m=lambda:sum(d.mem().values())
try:
    d.go('http://127.0.0.1:8099/%s.html'%page)
    if css:d.js('const s=document.createElement("style");s.textContent=arguments[0];document.head.append(s);dispatchEvent(new Event("resize"))',css)
    time.sleep(3);H=d.js('return document.documentElement.scrollHeight-innerHeight');o=[m()];N=10
    for i in range(N):d.ajs(T,H*i/N,H*(i+1)/N,2500);o.append(m())
    time.sleep(4);o.append('idle');o.append(m());d.ajs(T,H,0,6000);o.append('back');o.append(m());time.sleep(4);o.append(m())
    print(page,H,css[:60] or 'as is',o)
finally:d.end()
