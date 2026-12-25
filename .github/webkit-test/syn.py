import os
S=os.environ.get('WORK','/tmp/mag-work')+'/host/'
def pg(css,body,js=''):return '<!DOCTYPE html><meta charset=utf-8><meta name=viewport content="width=device-width"><style>body{margin:0;background:#fbf9f3}%s</style><body>%s<script>%s</script>'%(css,body,js)
P=''.join('<section class=p style="z-index:%d;background:hsl(%d,60%%,92%%)">%s</section>%s'%(i*2,i*40,''.join('<p style="padding:30px;margin:0">第 %d 段</p>'%j for j in range(30)),'<i class="g gap"></i>') for i in range(8))
base='.p{height:2700px;overflow:clip;position:relative}.g{display:block;height:560px}'
st='.p{position:sticky;top:calc(100vh - 2700px);bottom:calc(100vh - 2700px)}'
vt='body{timeline-scope:%s}'%','.join('--g%d'%i for i in range(8))+''.join('.g:nth-of-type(%d){view-timeline:--g%d block}.p:nth-of-type(%d){animation:in linear backwards;animation-timeline:--g%d;animation-range:cover 0%% cover 100%%}'%(i+1,i,i+2,i) for i in range(8))+'@keyframes in{from{transform:translate3d(0,100vh,0)}}'
fx='.r{position:fixed;left:8px;top:12px;bottom:12px;width:6px;background:linear-gradient(red,blue);z-index:99}'
V={'s0':pg(base,P),'s1':pg(base+fx,P+'<div class=r></div>'),'s2':pg(base+st,P),'s3':pg(base+st+vt,P),
's4':pg(base+st+vt+fx+'.r div{will-change:transform;width:18px;height:60px;background:#f0a}',P+'<div class=r><div></div></div>')}
for k,v in V.items():open(S+'v_'+k+'.html','w').write(v)
b0=base+fx
two='.p:nth-of-type(-n+2){position:sticky;top:calc(100vh - 2700px)}'
W={'t1':pg(base+two,P),  # only two sticky pages
't2':pg(base+st+'.p:nth-of-type(n+3){content-visibility:hidden}',P),
't3':pg(base+'.p:nth-of-type(-n+2){will-change:transform}',P), # two composited, no sticky
't4':pg(base+st.replace('bottom:calc(100vh - 2700px)',''),P),
't5':pg(base+st+'.p{overflow:visible}',P),
't6':pg(base+st+'.p{height:900px;top:calc(100vh - 900px);bottom:auto}',P)}
for k,v in W.items():open(S+'v_'+k+'.html','w').write(v)
