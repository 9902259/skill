# 從 now.html 產生只差一處的版本，用來找洩漏：variants.py 資料夾
import sys,os
D=sys.argv[1];s=open(D+'/now.html',encoding='utf8').read()
def v(n,*rs):
    t=s
    for a,b in rs:
        assert t.count(a)>=1,(n,a[:60]);t=t.replace(a,b)
    open('%s/%s.html'%(D,n),'w',encoding='utf8').write(t)
MAN=r'''function bez(x){ for (var t = x, n = 0; n < 6; n++){ var u = 1 - t; t -= (1.2*u*u*t + 1.8*u*t*t + t*t*t - x) / (1.2*u*u + 1.2*u*t + 1.2*t*t || 1); } return 3*(1-t)*t*t + t*t*t; }
  var NUM = /-?[\d.]+(?:e-?\d+)?(?=vh|vw|%|deg|px|[,)])/g;
  function Man(el, kf, fill){
    var me = this; this.el = el; this.fill = fill; this.on = false; this.tr = {};
    kf.forEach(function(k, i){ ["transform", "opacity"].forEach(function(c){
      if (k[c] == null) return;
      (me.tr[c] = me.tr[c] || []).push({ o: k.offset != null ? k.offset : i / (kf.length - 1), v: c === "opacity" ? +k[c] : k[c], n: c === "transform" ? (k[c].match(NUM) || []).map(Number) : 0, e: !!k.easing });
    }); });
    this.org = kf[0].transformOrigin || "";
  }
  Man.prototype.cancel = function(){ if (!this.on) return; this.on = false; var s = this.el.style; s.transform = s.opacity = s.transformOrigin = ""; };
  Object.defineProperty(Man.prototype, "currentTime", { set: function(v){
    if ((v < 0 && this.fill !== "backwards" && this.fill !== "both") || (v >= 1000 && this.fill !== "forwards" && this.fill !== "both")){ this.cancel(); return; }
    var p = Math.max(0, Math.min(1, v / 1000)), s = this.el.style; this.on = true;
    for (var c in this.tr){
      var K = this.tr[c], i = 0; while (i < K.length - 2 && p > K[i+1].o) i++;
      var a = K[i], b = K[i+1], q = Math.max(0, Math.min(1, (p - a.o) / (b.o - a.o))); if (a.e) q = bez(q);
      if (c === "opacity") s.opacity = a.v + (b.v - a.v) * q;
      else { var z = 0; s.transform = b.v.replace(NUM, function(){ var x = a.n.length ? a.n[z] : 1, y = b.n[z++]; return (x + (y - x) * q).toFixed(4); }); }
    }
    if (this.org) s.transformOrigin = this.org;
  } });
  function anim(el, kf, i, fill){ var m = new Man(el, kf, fill); m.currentTime = at1000(i); return m; }
  function animOld(el, kf, i, fill){'''
NV='var native = !reduced && typeof ViewTimeline === "function";'
v('v_noanim',('if (!pg || i < 1 || turns[i]) return;','return;'),('if (fi === i || !fxEl || reduced) return;','return;'))
v('v_noturn',('if (!pg || i < 1 || turns[i]) return;','return;'))
v('v_nofx',('if (fi === i || !fxEl || reduced) return;','return;'))
v('v_origin',('transformOrigin: "50% calc(100% - 50vh)"','transformOrigin: "50% 100%"'))
v('v_style',(NV,'var native = false;'),('function anim(el, kf, i, fill){',MAN))
