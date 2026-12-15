from flask import Flask, request, jsonify, render_template_string
import random

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CLICK AI</title>
<style>
body{background:#000;color:#fff;font-family:Arial;text-align:center;margin:0;padding:10px}
h1{color:#00ff88;font-size:32px;margin-top:20px}
#chat{background:#111;border-radius:15px;padding:15px;height:400px;overflow-y:auto;text-align:left;margin:10px}
.user{color:#00ff88;margin:8px 0}
.ai{color:white;margin:8px 0}
input{width:70%;padding:12px;border-radius:20px;border:none;outline:none}
button{padding:12px 18px;background:#00ff88;border:none;border-radius:20px;font-weight:bold}
</style>
</head>
<body>
<h1>🔥 CLICK AI 🔥</h1>
<div id="chat"><div class="ai">AI: Hello bhai! Kuch bhi puch!</div></div>
<br>
<input id="msg" placeholder="Yahan likh...">
<button onclick="send()">Bhejo</button>
<script>
async function send(){
let m=document.getElementById('msg').value;
if(!m) return;
let c=document.getElementById('chat');
c.innerHTML+=`<div class='user'>Tu: ${m}</div>`;
document.getElementById('msg').value='';
let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({msg:m})});
let d=await r.json();
c.innerHTML+=`<div class='ai'>AI: ${d.reply}</div>`;
c.scrollTop=c.scrollHeight;
}
</script>
</body>
</html>
"""

def get_reply(msg):
    msg = msg.lower()
    if "hello" in msg or "hi" in msg or "hey" in msg:
        return "Hello bhai! Kaise ho? Kuch bhi puch lo!"
    if "kaise ho" in msg:
        return "Main ekdum mast hu bhai! Tu bata kaisa hai?"
    if "joke" in msg:
        return random.choice([
            "Ek aadmi doctor ke paas gaya, bola doctor mujhe bhoolne ki bimari hai, doctor bola kab se? Aadmi bola kab se kya?",
            "Teacher: Kal homework kyu nahi kiya? Baccha: Sir light chali gayi thi, Teacher: To mombatti me kar lete, Baccha: Sir mombatti bhi light se hi jalti hai na?",
            "Pappu: Papa mujhe 100 rupaye chahiye, Papa: 80 kyu chahiye? Pappu: Papa 100 bola tha, Papa: Acha 60 le le!"
        ])
    if "kaun ho" in msg or "naam" in msg:
        return "Main CLICK AI hu bhai! Tera apna AI!"
    if "kya kar" in msg:
        return "Main baat kar sakta hu, joke suna sakta hu, aur teri help kar sakta hu!"
    if "bye" in msg:
        return "Bye bhai! Fir milenge! 🔥"
    if "love" in msg:
        return "Aww bhai, love you too! 😊"
    if "kha" in msg or "khana" in msg:
        return "Maine to
