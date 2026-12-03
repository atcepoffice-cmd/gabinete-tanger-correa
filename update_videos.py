#!/usr/bin/env python3
"""Atualiza data/videos.json com os vídeos mais recentes do canal de YouTube.
Se algo falhar, não altera nada (o site continua com os vídeos anteriores)."""
import json, re, sys, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path

HANDLE = "antoniotangercorrea"          # canal: youtube.com/@antoniotangercorrea
OUT = Path(__file__).resolve().parent.parent / "data" / "videos.json"
UA = {"User-Agent": "Mozilla/5.0 (site-update)"}

def get(url):
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=30).read()

try:
    html = get(f"https://www.youtube.com/@{HANDLE}").decode("utf-8", "ignore")
    m = re.search(r'"channelId":"(UC[\w-]{22})"', html) or re.search(r'channel_id=(UC[\w-]{22})', html)
    if not m:
        raise RuntimeError("não encontrei o identificador do canal")
    feed = get(f"https://www.youtube.com/feeds/videos.xml?channel_id={m.group(1)}")
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    vids = []
    for e in ET.fromstring(feed).findall("a:entry", ns):
        vids.append({"id": e.find("yt:videoId", ns).text, "titulo": e.find("a:title", ns).text.strip()})
        if len(vids) == 6:
            break
    if not vids:
        raise RuntimeError("lista vazia")
except Exception as exc:
    print("Vídeos: sem alterações (", exc, ")")
    sys.exit(0)

new = json.dumps(vids, ensure_ascii=False, indent=2) + "\n"
if not OUT.exists() or OUT.read_text(encoding="utf-8") != new:
    OUT.write_text(new, encoding="utf-8")
    print("Vídeos atualizados:", len(vids))
else:
    print("Vídeos: já estava atualizado")
