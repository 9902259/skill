# 逐頁記憶體：像讀者一樣一頁一頁往下滑，每頁停下後記錄。pages.py 連接埠 頁面 [起始頁] [結束頁]
# 欄位：網頁程序 RssAnon、所有程序 Pss 合計（MB）、有 src 的照片數和解碼後估計 MB（寬×高×4）、可繪製的卡片數、動畫數
# 環境變數 CSS='規則' 會加上樣式，SUM=1 只印每頁的 RssAnon。用來逐項關掉、找出是什麼在累積
# 峰值：捲過這一頁和翻到下一頁途中，每 0.1 秒取樣的 RssAnon 最大值。起始頁大於 1 時直接跳過去，用來分辨累積和尖峰
import sys,time,os,threading
if os.environ.get('BROWSER'):from apple import WD
else:from wd import WD
port,page=int(sys.argv[1]),sys.argv[2];A=int(sys.argv[3]) if len(sys.argv)>3 else 1;B=int(sys.argv[4]) if len(sys.argv)>4 else 99
F='const [A,B,ms]=arguments;let t0=0;requestAnimationFrame(function k(t){t0=t0||t;const p=Math.min(1,(t-t0)/ms);scrollTo({top:A+(B-A)*p,behavior:"instant"});p<1?requestAnimationFrame(k):done(1)})'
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
    threading.Thread(target=watch,daemon=True).start();B=min(B,len(top)-1);print("載入後",m(),flush=True) if not os.environ.get("SUM") else 0
    d.js('scrollTo({top:arguments[0],behavior:"instant"})',top[A-1]);time.sleep(1.2)
    L=[]
    for i in range(A,B+1):
        pk[0]=0;s=d.js(S);a=m();p=d.total()['合計'];L.append(a)
        d.ajs(F,top[i-1],top[i],max(1000,(top[i]-top[i-1])/2.5));time.sleep(.9)
        if not os.environ.get('SUM'):print('第%2d頁 RssAnon %d Pss %d | 照片 %d 張 %d MB（大於 8 MB 的 %d 張）卡片 %d 動畫 %d | 途中峰值 %d'%(i,a,p,s[0],s[1],s[4],s[2],s[3],pk[0]),flush=True)
    d.js('scrollTo({top:0,behavior:"instant"})');time.sleep(4);print(page,os.environ.get('CSS','')[:70] or '原樣','| 每頁',L,'| 回到頂端',m(),flush=True)
finally:run[0]=0;d.end()
