# 逐頁記憶體：像讀者一樣一頁一頁往下滑，每頁停下後記錄。pages.py 連接埠 頁面 [起始頁] [結束頁]
# 欄位：網頁程序 RssAnon、所有程序 Pss 合計（MB）、有 src 的照片數和解碼後估計 MB（寬×高×4）、可繪製的卡片數、動畫數
# FAST=1 每秒約 3000 px 連續往下甩、中間不停，並印出途中同時存在的照片數、解碼 MB 和可繪製卡片的最大值
# 環境變數 CSS='規則' 會加上樣式，SUM=1 只印每頁的 RssAnon。用來逐項關掉、找出是什麼在累積
# 峰值：捲過這一頁和翻到下一頁途中，每 0.1 秒取樣的 RssAnon 最大值。起始頁大於 1 時直接跳過去，用來分辨累積和尖峰
import sys,time,os,threading
BR=os.environ.get('BROWSER')
if os.environ.get('BROWSER'):from apple import WD
else:from wd import WD
Q=bool(os.environ.get('FAST'));port,page=int(sys.argv[1]),sys.argv[2];A=int(sys.argv[3]) if len(sys.argv)>3 else 1;B=int(sys.argv[4]) if len(sys.argv)>4 else 99
F='const [A,B,ms]=arguments;let t0=0;requestAnimationFrame(function k(t){t0=t0||t;const p=Math.min(1,(t-t0)/ms);scrollTo({top:A+(B-A)*p,behavior:"instant"});p<1?requestAnimationFrame(k):done(1)})'
W='''const X=window.__pk=window.__pk||{n:0,mb:0,c:0};clearInterval(window.__pt);window.__pt=setInterval(()=>{let mb=0,n=0;const u=new Set();document.querySelectorAll("#magView img[src]").forEach(e=>{if(e.closest("#listView")||u.has(e.currentSrc))return;u.add(e.currentSrc);n++;mb+=e.naturalWidth*e.naturalHeight*4/1048576});X.n=Math.max(X.n,n);X.mb=Math.max(X.mb,Math.round(mb));X.c=Math.max(X.c,[...document.querySelectorAll("#magView .item")].filter(e=>!e.classList.contains("far")&&!e.closest(".off")).length)},50)'''
S='''const I=[...document.images].filter(e=>e.getAttribute("src"));let u={};I.forEach(e=>u[e.currentSrc]=e.naturalWidth*e.naturalHeight*4/1048576);
return [I.length,Math.round(Object.values(u).reduce((a,b)=>a+b,0)),[...document.querySelectorAll(".item")].filter(e=>!e.classList.contains("far")&&!e.closest(".off")).length,document.getAnimations().length,Object.values(u).filter(x=>x>8).length]'''
d=WD(port);pk=[0];run=[1];m=lambda:sum(d.mem().values())
def watch():
    while run[0]:pk[0]=max(pk[0],m());time.sleep(.1)
try:
    d.go('http://127.0.0.1:8099/%s.html'%page);time.sleep(3)
    if os.environ.get('CSS'):d.js('const s=document.createElement("style");s.textContent=arguments[0];document.head.append(s);dispatchEvent(new Event("resize"))',os.environ['CSS']);time.sleep(1)
    G=d.js('return [...document.querySelectorAll(".gap")].map(g=>[Math.round(g.getBoundingClientRect().top+scrollY),g.offsetHeight,innerHeight])')
    top=[0]+[t+h for t,h,v in G]+[d.js('return document.documentElement.scrollHeight-innerHeight')]
    print('頁頂位置',top[:4],'…',top[-1],'可見狀態',d.js('return document.visibilityState+" 焦點 "+document.hasFocus()'),flush=True)
    threading.Thread(target=watch,daemon=True).start();B=min(B,len(top)-1);print("載入後",m(),flush=True) if not os.environ.get("SUM") else 0
    d.js('scrollTo({top:arguments[0],behavior:"instant"})',top[A-1]);time.sleep(1.2)
    L=[];K=[];Y=[];d.js(W)
    for i in range(A,B+1):
        pk[0]=0;s=d.js(S);a=m();p=d.total()['合計'];L.append(a)
        d.ajs(F,top[i-1],top[i],max(300,(top[i]-top[i-1])/3) if Q else max(1000,(top[i]-top[i-1])/2.5))
        if not Q:time.sleep(.9)
        K.append(pk[0]);Y.append(round(d.js('return scrollY')))
        if not os.environ.get('SUM'):print('第%2d頁 RssAnon %d Pss %d | 照片 %d 張 %d MB（大於 8 MB 的 %d 張）卡片 %d 動畫 %d | 途中峰值 %d'%(i,a,p,s[0],s[1],s[4],s[2],s[3],pk[0]),flush=True)
    # LAPS=3 再從頭滑幾遍：不再增加就是有上限的快取，一直增加才是洩漏
    for n in range(1,int(os.environ.get('LAPS',1))):
        d.js('scrollTo({top:0,behavior:"instant"})');time.sleep(1);pk[0]=0
        for i in range(A,B+1):d.ajs(F,top[i-1],top[i],max(300,(top[i]-top[i-1])/3))
        print('第',n+1,'遍：峰值',pk[0],'結束',m(),flush=True)
    e=m();time.sleep(4);x=d.js('return window.__pk');print('同時存在（最多）：照片 %d 張、解碼 %d MB、可繪製卡片 %d | 停下時 %d，停 4 秒後 %d'%(x['n'],x['mb'],x['c'],e,m()),flush=True)
    d.js('scrollTo({top:0,behavior:"instant"})');time.sleep(4);print(page,os.environ.get('CSS','')[:70] or '原樣','| 每頁',L,'| 途中峰值',K,'| 捲到',Y if BR else '','| 回到頂端',m(),flush=True)
finally:run[0]=0;d.end()
