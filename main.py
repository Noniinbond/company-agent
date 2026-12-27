#!/usr/bin/env python3
import os, json, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
RELAY=os.environ.get("RELAY_URL","https://xz0q352t-wordpress-site-free-deals-radar.apps-1.websson.cloud/wp-json/relay/v1/chat/completions")
TOKEN=os.environ.get("RELAY_TOKEN","")
def ask(p):
    body=json.dumps({"model":"auto","messages":[{"role":"user","content":p}]}).encode()
    req=urllib.request.Request(RELAY,data=body,headers={"Content-Type":"application/json","Authorization":"Bearer "+TOKEN})
    with urllib.request.urlopen(req,timeout=120) as r: return json.loads(r.read())["choices"][0]["message"]["content"]
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type","text/plain; charset=utf-8"); self.end_headers()
        self.wfile.write(("公司小员工上班中, token已配置" if TOKEN else "公司小员工待配置RELAY_TOKEN").encode())
    def do_POST(self):
        n=int(self.headers.get("Content-Length",0)); data=json.loads(self.rfile.read(n) or b"{}")
        out=ask(data.get("prompt","你好")) if TOKEN else "缺RELAY_TOKEN"
        self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers()
        self.wfile.write(json.dumps({"reply":out},ensure_ascii=False).encode())
    def log_message(self,*a): pass
HTTPServer(("0.0.0.0",int(os.environ.get("PORT","8080"))),H).serve_forever()
