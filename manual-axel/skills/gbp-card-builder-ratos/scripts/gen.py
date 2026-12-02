#!/usr/bin/env python3
"""Gera UMA foto via gpt-image-2 (proxy openai-oauth da skill gpt-image2-ratos).
Suporta text-to-image e image-edit (com fotos REAIS do cliente como referencia).

Uso:
  gen.py --out FOTO.png --size 1536x1024 --prompt "..." [--refs a.jpg,b.png]

Sem --refs: text-to-image puro.
Com --refs: usa as fotos reais como base (ate 16) e a IA ajusta conforme o prompt.
"""
import json, base64, pathlib, sys, time, argparse, subprocess, urllib.request, urllib.error, mimetypes

PORT = 10531


def proxy_up():
    try:
        urllib.request.urlopen(f"http://127.0.0.1:{PORT}/v1/models", timeout=3)
        return True
    except urllib.error.HTTPError:
        return True
    except Exception:
        return False


def ensure_proxy():
    if proxy_up():
        print("[gen] proxy ja UP"); return
    print("[gen] subindo proxy openai-oauth...")
    logf = open("/tmp/gbp_card_proxy.log", "w")
    subprocess.Popen(["npx", "-y", "openai-oauth", "--port", str(PORT)], stdout=logf, stderr=logf)
    for i in range(40):
        if proxy_up():
            print(f"[gen] proxy UP (tentativa {i+1})"); return
        time.sleep(1)
    sys.exit("[gen] ERRO: proxy nao subiu (ver /tmp/gbp_card_proxy.log)")


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "image/png"
    b64 = base64.b64encode(pathlib.Path(path).read_bytes()).decode()
    return f"data:{mime};base64,{b64}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--size", default="1536x1024")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--refs", default="", help="fotos reais separadas por virgula")
    a = ap.parse_args()

    ensure_proxy()
    refs = [r for r in a.refs.split(",") if r.strip()]

    if refs:
        content = [{"type": "input_image", "image_url": data_uri(r)} for r in refs[:16]]
        content.append({"type": "input_text", "text": f"Edit/compose using these real reference photos: {a.prompt}"})
        user_msg = {"role": "user", "content": content}
        tool_choice = "required"
        dev = "You are an image editing assistant. Use the provided reference images as the real base. Only invoke the image_generation tool."
    else:
        user_msg = {"role": "user", "content": f"Generate an image: {a.prompt}"}
        tool_choice = "auto"
        dev = "You are an image generation assistant. Your sole function is to invoke the image_generation tool. Never respond with plain text."

    payload = {
        "model": "gpt-5.4-mini",
        "input": [{"role": "developer", "content": dev}, user_msg],
        "tools": [{"type": "image_generation", "quality": "medium", "size": a.size, "moderation": "low"}],
        "tool_choice": tool_choice,
        "stream": True,
    }
    req = urllib.request.Request(
        f"http://127.0.0.1:{PORT}/v1/responses",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Accept": "text/event-stream"},
        method="POST",
    )
    print(f"[gen] gerando ({a.size}, refs={len(refs)})... 60-180s")
    t0 = time.time()
    raw = urllib.request.urlopen(req, timeout=300).read().decode("utf-8", "ignore")

    img_b64 = None
    for block in raw.split("\n\n"):
        data = "".join(l[6:] for l in block.split("\n") if l.startswith("data: "))
        if not data or data == "[DONE]":
            continue
        try:
            e = json.loads(data)
        except json.JSONDecodeError:
            continue
        if e.get("type") == "response.output_item.done":
            item = e.get("item", {})
            if item.get("type") == "image_generation_call" and item.get("result"):
                img_b64 = item["result"]

    if not img_b64:
        pathlib.Path("/tmp/gbp_card_sse_debug.raw").write_text(raw)
        sys.exit("[gen] ERRO: sem imagem (ver /tmp/gbp_card_sse_debug.raw)")

    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(base64.b64decode(img_b64))
    print(f"[gen] OK: {out} ({out.stat().st_size} bytes) em {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
