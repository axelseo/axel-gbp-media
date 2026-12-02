"""gpt-image-2 pelo proxy openai-oauth (OAuth do plano ChatGPT), chamando a Images API direto.

Sem referência:  POST /v1/images/generations   (JSON)
Com referência:  POST /v1/images/edits         (multipart, image[] até 16)

Uso:
  python3 gen.py <saida.png> <prompt.txt> [--ref a.png b.png ...] [--quality low|medium|high] [--size 1024x1024]

Sobe o proxy (npx -y openai-oauth --port 10531) se ele ainda não estiver no ar e o deixa rodando.
Por que não a Responses API: o proxy atual descarta a tool image_generation (tools: []) e não aceita
os modelos de chat antigos (ex.: gpt-5.4-mini). Testado em 2026-10-28.
"""
import argparse
import base64
import io
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid

PORT = 10531
BASE = f"http://127.0.0.1:{PORT}"

ap = argparse.ArgumentParser()
ap.add_argument("out")
ap.add_argument("prompt_file")
ap.add_argument("--ref", nargs="*", default=[])
ap.add_argument("--quality", default="medium")
ap.add_argument("--size", default="1024x1024")
a = ap.parse_args()


def proxy_up():
    try:
        urllib.request.urlopen(BASE + "/v1/models", timeout=3)
        return True
    except urllib.error.HTTPError:
        return True
    except Exception:
        return False


if not proxy_up():
    log = open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "proxy.log"), "a")
    subprocess.Popen(["npx", "-y", "openai-oauth", "--port", str(PORT)], stdout=log, stderr=log, start_new_session=True)
    for i in range(60):
        time.sleep(1)
        if proxy_up():
            print(f"[gen] proxy UP em {i + 1}s", file=sys.stderr)
            break
    else:
        sys.exit("[gen] proxy não subiu em 60s; ver proxy.log")

prompt = open(a.prompt_file, encoding="utf-8").read().strip()
campos = {"model": "gpt-image-2", "prompt": prompt, "size": a.size, "quality": a.quality, "n": "1"}

if a.ref:
    from PIL import Image  # só no modo com referência
    b = uuid.uuid4().hex
    parts = [f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in campos.items()]
    for i, r in enumerate(a.ref):
        im = Image.open(r).convert("RGBA")
        im.thumbnail((1024, 1024))
        buf = io.BytesIO()
        im.save(buf, "PNG")
        parts.append(f'--{b}\r\nContent-Disposition: form-data; name="image[]"; filename="ref{i}.png"\r\n'
                     f'Content-Type: image/png\r\n\r\n'.encode() + buf.getvalue() + b"\r\n")
    parts.append(f"--{b}--\r\n".encode())
    req = urllib.request.Request(BASE + "/v1/images/edits", data=b"".join(parts),
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}"})
else:
    campos["n"] = 1
    req = urllib.request.Request(BASE + "/v1/images/generations", data=json.dumps(campos).encode(),
                                 headers={"Content-Type": "application/json"})

t0 = time.time()
try:
    r = json.loads(urllib.request.urlopen(req, timeout=600).read())
except urllib.error.HTTPError as e:
    sys.exit(f"[gen] HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:600]}")
d = (r.get("data") or [{}])[0]
if not d.get("b64_json"):
    sys.exit(f"[gen] sem imagem na resposta: {json.dumps(r)[:600]}")
open(a.out, "wb").write(base64.b64decode(d["b64_json"]))
print(f"[gen] salvo {a.out} ({os.path.getsize(a.out)} bytes) em {time.time() - t0:.0f}s")
