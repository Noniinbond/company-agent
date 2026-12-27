#!/usr/bin/env python3
import os, json, urllib.request, urllib.parse, urllib.error, xml.etree.ElementTree as ET
from http.server import BaseHTTPRequestHandler, HTTPServer
SYBIL=os.environ.get("SYBIL_API_KEY",""); DOTS=os.environ.get("DOTS_API_KEY",""); RELAY=os.environ.get("RELAY_TOKEN","")
def ask(p):
    if DOTS: url,model,tok="https://note3-prev-api.askdiandian.com/v1/chat/completions","dots3-note-prev",DOTS
    elif SYBIL: url,model,tok="https://api.hub.sybil.com/v1/chat/completions","deepseek-ai/DeepSeek-V4.1-Flash-1214",SYBIL
    else: url,model,tok="https://xz0q352t-wordpress-site-free-deals-radar.apps-1.websson.cloud/wp-json/relay/v1/chat/completions","auto",RELAY
    body=json.dumps({"model":model,"messages":[{"role":"user","content":p}],"max_tokens":4000,"chat_template_kwargs":{"enable_thinking":False}}).encode()
    req=urllib.request.Request(url,data=body,headers={"Content-Type":"application/json","Authorization":"Bearer "+tok,"api-key":tok})
    try:
        with urllib.request.urlopen(req,timeout=120) as r: m=json.loads(r.read())["choices"][0]["message"];return m.get("content") or m.get("reasoning_content") or str(m)
    except Exception as e: return f"调用失败:{e}"
def fetch(url):
    req=urllib.request.Request(url,headers={"User-Agent":"company-research-worker/1.0"})
    with urllib.request.urlopen(req,timeout=30) as r: return r.read().decode("utf-8","ignore")
def research(q):
    papers=[]
    try:
        x=fetch("https://export.arxiv.org/api/query?"+urllib.parse.urlencode({"search_query":"all:"+q,"start":0,"max_results":8,"sortBy":"submittedDate","sortOrder":"descending"}))
        root=ET.fromstring(x); ns={"a":"http://www.w3.org/2005/Atom"}
        for e in root.findall("a:entry",ns):
            papers.append({"title":e.findtext("a:title","",ns).strip(),"date":e.findtext("a:published","",ns)[:10],"url":e.findtext("a:id","",ns),"abstract":e.findtext("a:summary","",ns).strip()[:700]})
    except Exception as e: papers.append({"error":f"arXiv:{e}"})
    try:
        s=json.loads(fetch("https://api.semanticscholar.org/graph/v1/paper/search?"+urllib.parse.urlencode({"query":q,"limit":5,"fields":"title,year,url,abstract,citationCount,openAccessPdf"})))
        for p in s.get("data",[]): papers.append({"title":p.get("title"),"date":p.get("year"),"url":p.get("url"),"abstract":(p.get("abstract") or "")[:700],"citations":p.get("citationCount")})
    except Exception as e: papers.append({"error":f"SemanticScholar:{e}"})
    prompt=("你是科研小员工，只根据下面真实检索结果做初筛，不要编造。硬约束：RTX4090x2、无闭源API、开源可复现优先。输出中文：每篇标题/日期/链接/一句话贡献/双卡可行性/是否值得精读。最后给Top3。\n查询:"+q+"\n结果:"+json.dumps(papers,ensure_ascii=False))
    return ask(prompt)
class H(BaseHTTPRequestHandler):
    def send(self,code,ctype,body):
        self.send_response(code);self.send_header("Content-Type",ctype);self.end_headers();self.wfile.write(body.encode() if isinstance(body,str) else body)
    def do_GET(self):
        u=urllib.parse.urlparse(self.path); qs=urllib.parse.parse_qs(u.query)
        if u.path=="/research":
            q=qs.get("q",["self-evolving agent"])[0]; self.send(200,"application/json",json.dumps({"query":q,"reply":research(q)},ensure_ascii=False)); return
        self.send(200,"text/plain; charset=utf-8","公司科研小员工上班中, dots已接, /research?q=self-evolving+agent" if DOTS else "公司小员工待配置")
    def do_POST(self):
        n=int(self.headers.get("Content-Length",0)); data=json.loads(self.rfile.read(n) or b"{}")
        out=research(data.get("query") or data.get("prompt","self-evolving agent")) if data.get("mode")=="research" else ask(data.get("prompt","你好"))
        self.send(200,"application/json",json.dumps({"reply":out},ensure_ascii=False))
    def log_message(self,*a): pass
HTTPServer(("0.0.0.0",int(os.environ.get("PORT","8080"))),H).serve_forever()
