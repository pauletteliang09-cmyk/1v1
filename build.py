#!/usr/bin/env python3
"""Encrypt src/content.html into a password-locked index.html.

AES-256-GCM, key from PBKDF2-HMAC-SHA256 (600,000 iterations, random salt).
The browser decrypts with WebCrypto; nothing readable is stored in the page.
Usage: python3 build.py <password>
"""
import base64, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 600_000
here = os.path.dirname(os.path.abspath(__file__))
pw = sys.argv[1].encode()
plain = open(os.path.join(here, "src", "content.html"), "rb").read()
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw)
ct = AESGCM(key).encrypt(iv, plain, None)
b = lambda x: base64.b64encode(x).decode()

page = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Locked: 7SSMM603 session</title>
<style>
:root{--paper:#F6F8F7;--ink:#1E2A32;--ink2:#4A5862;--rule:#D5DCD9;--indigo:#3346A8;--avoid:#B3261E}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--paper);color:var(--ink);font:16px/1.5 -apple-system,"Segoe UI",Roboto,Arial,sans-serif;padding:20px}
form{width:100%;max-width:380px;background:#fff;border:1px solid var(--rule);border-radius:8px;padding:28px}
h1{font:700 1.4rem/1.25 Georgia,"Times New Roman",serif;margin:0 0 6px}
p{color:var(--ink2);margin:0 0 18px;font-size:.92rem}
label{display:block;font-size:.85rem;margin-bottom:6px}
input[type=password]{width:100%;font:inherit;padding:10px 12px;border:1px solid var(--rule);border-radius:6px}
input:focus-visible,button:focus-visible{outline:3px solid var(--indigo);outline-offset:2px}
.row{display:flex;align-items:center;gap:8px;margin:12px 0 18px;font-size:.85rem;color:var(--ink2)}
button{width:100%;font-weight:600;font-size:.95rem;font-family:inherit;padding:10px;border:0;border-radius:6px;background:var(--ink);color:#fff;cursor:pointer}
button[disabled]{opacity:.6;cursor:wait}
#msg{min-height:1.4em;margin:12px 0 0;font-size:.88rem;color:var(--avoid)}
</style>
</head>
<body>
<form id="f" autocomplete="off">
  <h1>7SSMM603 coursework session</h1>
  <p>These materials are password protected. Enter the password you were given.</p>
  <label for="pw">Password</label>
  <input type="password" id="pw" required autofocus>
  <div class="row"><input type="checkbox" id="rem"><label for="rem" style="margin:0">Keep unlocked on this device</label></div>
  <button type="submit" id="go">Unlock</button>
  <p id="msg" role="alert"></p>
</form>
<script>
var D={salt:"%SALT%",iv:"%IV%",ct:"%CT%",it:%ITER%};
function u8(s){var b=atob(s),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a;}
async function open_(pw){
  var base=await crypto.subtle.importKey("raw",new TextEncoder().encode(pw),"PBKDF2",false,["deriveKey"]);
  var key=await crypto.subtle.deriveKey({name:"PBKDF2",salt:u8(D.salt),iterations:D.it,hash:"SHA-256"},base,{name:"AES-GCM",length:256},false,["decrypt"]);
  var pt=await crypto.subtle.decrypt({name:"AES-GCM",iv:u8(D.iv)},key,u8(D.ct));
  return new TextDecoder().decode(pt);
}
function show(html){document.open();document.write(html);document.close();}
var KEY="k603_pw";
(async function(){try{var s=localStorage.getItem(KEY)||sessionStorage.getItem(KEY);if(s){show(await open_(s));}}catch(e){}})();
document.getElementById("f").addEventListener("submit",async function(e){
  e.preventDefault();var pw=document.getElementById("pw").value,btn=document.getElementById("go"),msg=document.getElementById("msg");
  if(!window.crypto||!crypto.subtle){msg.textContent="This browser can't decrypt the page. Open it over https or in a current version of Chrome, Safari, Edge or Firefox.";return;}
  btn.disabled=true;btn.textContent="Unlocking…";msg.textContent="";
  try{var html=await open_(pw);
    try{if(document.getElementById("rem").checked)localStorage.setItem(KEY,pw);else sessionStorage.setItem(KEY,pw);}catch(_){}
    show(html);
  }catch(err){msg.textContent="That password didn't work. Check it and try again.";btn.disabled=false;btn.textContent="Unlock";}
});
</script>
</body>
</html>
"""
page = page.replace("%SALT%", b(salt)).replace("%IV%", b(iv)).replace("%CT%", b(ct)).replace("%ITER%", str(ITER))
out = os.path.join(here, "kcl_rm603_jzl", "index.html"); os.makedirs(os.path.dirname(out), exist_ok=True); open(out, "w").write(page)
print("index.html written,", len(page), "bytes")
