"""CLI + local HTTP server (stdlib only)."""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import demo, atlas, grafico_svg
from .pagina import PAGINA
PORTA=10120; VERSAO="1.0.0"
class H(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype="application/json"):
        data=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype+"; charset=utf-8")
        self.send_header("Content-Length",str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGINA,"text/html")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1012","porta":PORTA}))
        elif self.path=="/api/demo": self._send(200,json.dumps(demo(),ensure_ascii=False))
        else: self._send(404,json.dumps({"erro":"not found"}))
    def do_POST(self):
        if self.path!="/api/atlas": return self._send(404,json.dumps({"erro":"not found"}))
        try: payload=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
        except Exception: return self._send(400,json.dumps({"erro":"invalid json"}))
        self._send(200,json.dumps(atlas(payload),ensure_ascii=False))
    def log_message(self,*a): pass
def main(argv=None):
    args=[a for a in (argv if argv is not None else sys.argv[1:])]
    # accept --lang en|pt|es (interface/READMEs are trilingual; CLI output is English-first)
    out=[]; i=0
    while i<len(args):
        if args[i]=="--lang": i+=2; continue
        out.append(args[i]); i+=1
    args=out
    cmd=args[0] if args else "demo"
    if cmd=="--version": print(f"ara1012 {VERSAO}")
    elif cmd=="demo": print(json.dumps(demo(),ensure_ascii=False,indent=2))
    elif cmd=="atlas":
        payload=json.load(open(args[1],encoding="utf-8")) if len(args)>1 else {}
        print(json.dumps(atlas(payload),ensure_ascii=False,indent=2))
    elif cmd=="grafico":
        svg=grafico_svg()
        if len(args)>1: open(args[1],"w",encoding="utf-8",newline="\n").write(svg)
        else: sys.stdout.write(svg)
    elif cmd=="serve":
        print(f"ara1012 http://127.0.0.1:{PORTA}"); HTTPServer(("127.0.0.1",PORTA),H).serve_forever()
    else: print("usage: ara1012 demo|atlas <file>|grafico [file]|serve|--version",file=sys.stderr); return 2
    return 0
