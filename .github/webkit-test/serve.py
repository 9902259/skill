# static server for host/, with Google Fonts passed through a disk cache
import http.server,socketserver,os,hashlib,subprocess,re,urllib.parse
S=os.environ.get('WORK','/tmp/mag-work')+'/';UA='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15'
def get(u):
    f=S+'font/w'+hashlib.md5(u.encode()).hexdigest()
    if not os.path.exists(f):
        r=subprocess.run(['curl','-sSf','-m','15','-A',UA,u],capture_output=True)
        if r.returncode:return b''
        open(f,'wb').write(r.stdout)
    return open(f,'rb').read()
class H(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def __init__(s,*a):super().__init__(*a,directory=S+'host')
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.startswith('/gf/'):
            d=get('https://'+s.path[4:]);t='font/woff2'
            if 'googleapis' in s.path:d=d.replace(b'https://fonts.gstatic',b'/gf/fonts.gstatic');t='text/css'
        elif s.path.split('?')[0].endswith('.html'):
            d=open(S+'host'+s.path.split('?')[0],encoding='utf8').read().replace('https://fonts.googleapis.com','/gf/fonts.googleapis.com').encode();t='text/html; charset=utf-8'
        else:return super().do_GET()
        s.send_response(200);s.send_header('Content-Type',t);s.send_header('Content-Length',str(len(d)));s.end_headers();s.wfile.write(d)
class T(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;request_queue_size=128
T(('127.0.0.1',8099),H).serve_forever()
