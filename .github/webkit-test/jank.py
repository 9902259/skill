# 第一次翻頁時，長影格出現在哪裡、其中 JavaScript 佔多久：jank.py port page [css]
# TURNS=1 只量第一次翻頁（冷啟動要每次重開瀏覽器，重新整理不算）
# START=top：先在前一頁的頂端停 0.9 秒，再一路捲到下一頁（預先排版的內容來得及生效）；沒設就從翻頁前一刻開始
# 每個長影格印成「進度%:整格毫秒/JavaScript 毫秒」。JavaScript 包含它自己觸發的同步排版，不含瀏覽器之後的樣式、排版和繪製
import sys,time,os
if os.environ.get('BROWSER'):from apple import WD
else:from wd import WD
W=os.environ.get('WORK','/tmp/mag-work')+'/host/';page=sys.argv[2]
T='''<script>(function(){window.__js=0;var d=0;function w(f){return typeof f!="function"?f:function(){var t=performance.now();d++;try{return f.apply(this,arguments)}finally{if(!--d)__js+=performance.now()-t}}}
var r=requestAnimationFrame,s=setTimeout,a=EventTarget.prototype.addEventListener;window.__raf=r.bind(window);window.requestAnimationFrame=function(f){return r.call(window,w(f))};window.setTimeout=function(f,t){return s.call(window,w(f),t)};
EventTarget.prototype.addEventListener=function(n,f,o){return a.call(this,n,f&&(f.__w=f.__w||w(f)),o)};
["IntersectionObserver","ResizeObserver"].forEach(function(n){var C=window[n];if(C)window[n]=function(f,o){return new C(w(f),o)}})})()</script>'''
s=open(W+page+'.html',encoding='utf8').read();assert '<head>' in s;open(W+page+'_t.html','w',encoding='utf8').write(s.replace('<head>','<head>'+T,1))
F='''const [A,B,ms]=arguments;const f=[];let t0=0,l=0,n=0,j=0,J=0,mx=0;__raf(function k(t){if(!t0){t0=l=t}else{n++;const g=t-l,q=__js-j;J+=q;mx=Math.max(mx,g);if(g>25)f.push(Math.round((t-t0)/ms*100)+'%:'+Math.round(g)+'/'+Math.round(q));l=t}j=__js;const p=Math.min(1,(t-t0)/ms);scrollTo({top:A+(B-A)*p,behavior:"instant"});p<1?__raf(k):done([Math.round(n*1000/(t-t0)),Math.round(mx),Math.round(J),f.join(' ')])})'''
d=WD(int(sys.argv[1]));R=[]
try:
    d.go('http://127.0.0.1:8099/%s_t.html'%page);time.sleep(2.5)
    if len(sys.argv)>3:d.js('const s=document.createElement("style");s.textContent=arguments[0];document.head.append(s)',sys.argv[3])
    G=d.js('return [...document.querySelectorAll(".gap")].map(g=>[Math.round(g.getBoundingClientRect().top+scrollY),g.offsetHeight,innerHeight])');y=0
    for i,(t,h,v) in enumerate(G[:int(os.environ.get('TURNS','99'))]):
        a=y if os.environ.get('START')=='top' else t-v-20;y=t+h
        d.js('scrollTo({top:arguments[0],behavior:"instant"})',a);time.sleep(.9);r=d.ajs(F,a,y,max(1000,(y-a)/3));R.append(r)
        if not os.environ.get('SUM'):print(i+1,'fps',r[0],'最長',r[1],'JS 共',r[2],'ms |',r[3],flush=True)
    print(page,'fps',[r[0] for r in R],'最長',[r[1] for r in R],'長影格數',sum(len(r[3].split()) for r in R),'JS ms',sum(r[2] for r in R),flush=True)
finally:d.end()
