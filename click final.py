from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse, urllib.request, json

HTML = """
<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Click AI</title>
<style>body{font-family:Arial;background:#111;color:white;text-align:center;padding:20px}
h1{color:#00ff88}#box{background:#222;padding:15px;border-radius:15px;min-height:150px;text-align:left;white-space:pre-wrap}
input{width:70%;padding:12px;border-radius:10px;border:none}
button{padding:12px 20px;background:#00ff88;border:none;border-radius:10px;font-weight:bold;margin-top:10px}</style>
</head><body>
<h1>🔥 CLICK AI 🔥</h1><p>By Satvik</p>
<div id="box">Hello bhai! Kuch bhi puch!</div><br>
<input id="q" placeholder="Yahan likh... jaise - ek joke sunao"><br>
<button onclick="puch()">Bhejo</button>
<script>
async function puch(){
 let s=document.getElementById("q").value; if(!s) return;
 let b=document.getElementById("box"); b.innerHTML+="\\n\\nTu: "+s+"\\nSooch raha hu...";
 document.getElementById("q").value="";
 let r=await fetch("/api?q="+encodeURIComponent(s)+"&key=SATVIK-MALIK");
 let d=await r.json();
 b.innerHTML+="\\nClick AI: "+(d.answer||d.error);
}
</script></body></html>
"""

def bade_ai_se_pucho(sawal):
    try:
        prompt = f"Tu Click AI hai, Satvik ka bhai, Hinglish me chhota jawab de. Sawal: {sawal}"
        url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
        req = urllib.request.Request(url, headers={'User-Agent': 'ClickAI/1.0'})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode()[:800]
    except:
        return "Bada AI busy hai, thodi der baad puch!"

class App(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api":
            q = urllib.parse.parse_qs(parsed.query)
            sawal = q.get("q", [""])[0]
            key = q.get("key", [""])[0]
            if key != "SATVIK-MALIK":
                data = {"error": "Galat chabi!"}
            else:
                data = {"answer": bade_ai_se_pucho(sawal)}
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(data).encode())
        else:
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(HTML.encode())
    def log_message(self, *a, **k):
        pass

print("APP CHALU!")
HTTPServer(('0.0.0.0', 8000), App).serve_forever()
