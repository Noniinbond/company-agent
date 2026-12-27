#!/usr/bin/env python3
import os, json, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer
SYBIL=os.environ.get("SYBIL_API_KEY","")
DOTS=os.environ.get("DOTS_API_KEY","")
RELAY=os.environ.get("RELAY_TOKEN","")
def ask(p):
    if DOTS:
        url,model,tok="https://note3-prev-api.askdiandian.com/v1/chat/completions","dots3-note-prev",DOTS
    elif SYBIL:
        url,model,tok="https://api.hub.sybil.com/v1/chat/completions","deepseek-ai/DeepSeek-V4.1-Flash-1214",SYBIL
    else:
        url,model,tok="https://xz0q352t-wordpress-site-free-deals-radar.apps-1.websson.cloud/wp-json/relay/v1/chat/completions","auto",RELAY
    body=json.dumps({"model":model,"messages":[{"role":"user","content":p}]}).encode()
    req=urllib.request.Request(url,data=body,headers={"Content-Type":"application/json","Authorization":"Bearer "+tok,"api-key":tok})
    try:
        with urllib.request.urlopen(req,timeout=120) as r: return json.loads(r.read())["choices"][0]["message"]["content"]
    except Exception as e: return f"调用失败:{e}"
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type","text/plain; charset=utf-8"); self.end_headers()
        self.wfile.write(("公司小员工上班中, dots已接" if DOTS else ("公司小员工上班中, Sybil已接" if SYBIL else "公司小员工待配置")).encode())
    def do_POST(self):
        n=int(self.headers.get("Content-Length",0)); data=json.loads(self.rfile.read(n) or b"{}")
        out=ask(data.get("prompt","你好"))
        self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers()
        self.wfile.write(json.dumps({"reply":out},ensure_ascii=False).encode())
    def log_message(self,*a): pass
HTTPServer(("0.0.0.0",int(os.environ.get("PORT","8080"))),H).serve_forever()
