import os, json, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

HTML = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>CLICK AI</title>
<style>body{background:#000;color:#fff;font-family:Arial;text-align:center;margin:0;padding:10px}
h1{color:#00ff88;font-size:32px}.box{background:#1a1a1a;border-radius:15px;padding:15px;height:400px;overflow-y:auto;text-align:left}
input{width:70%;padding:12px;border-radius:20px;border:none}button{padding:12px 18px;background:#00ff88;border:none;border-radius:20px;font-weight:bold}</style>
</head><body>
<h1>CLICK AI</h1><p>By Satvik</p>
<div class="box" id="chat"><div>Hello bhai! Main asli CLICK AI hu! Kuch bhi puch!</div></div><br>
<input id="msg" placeholder="Kuch bhi pucho...">
<button onclick="send()">Bhejo</button>
<script>
async function send(){
let m=document.getElementById('msg').value; if(!m) return;
let c=document.getElementById('chat'); c.innerHTML+="<div>Tu: "+m+"</div>"; c.innerHTML+="<div>Sooch raha hu...</div>";
document.getElementById('msg').value='';
let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({msg:m})});
let d=await r.json(); c.innerHTML+="<div>Click AI: "+d.reply+"</div>"; c.scrollTop=c.scrollHeight;
}</script></body></html>"""

def get_ai_reply(user_msg):
    api_key = os.environ.get('GEMINI_API_KEY', '')
    if not api_key:
