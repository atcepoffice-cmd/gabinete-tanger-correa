#!/usr/bin/env python3
"""Atualiza data/atividade.json a partir das bases de dados abertas do ParlTrack.
Regras de segurança:
  - se algo falhar, não altera nada;
  - um número nunca desce (durante o mandato só pode crescer), para evitar
    que dados incompletos estraguem o site;
  - só corre uma vez por dia."""
import io, json, sys, datetime, urllib.request
from pathlib import Path
import zstandard

MEP_ID = 257050
START = "2024-07-16"                       # início do mandato
BASE = "https://parltrack.eu/dumps/"
OUT = Path(__file__).resolve().parent.parent / "data" / "atividade.json"
STATE = OUT.with_name("atividade.estado.json")

def open_dump(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "site-update"})
    resp = urllib.request.urlopen(req, timeout=120)
    modified = resp.headers.get("Last-Modified")
    stream = zstandard.ZstdDecompressor().stream_reader(resp)
    return io.TextIOWrapper(stream, encoding="utf-8"), modified

def records(f):
    for line in f:
        line = line.strip().lstrip("[,").rstrip("]").strip()
        if not line.startswith("{"):
            continue
        try:
            yield json.loads(line)
        except ValueError:
            continue

def in_term(item):
    d = (item.get("date") or "")[:10] if isinstance(item, dict) else ""
    return d >= START if d else (isinstance(item, dict) and item.get("term") == 10)

def count_activities():
    f, modified = open_dump("ep_mep_activities.json.zst")
    keys = {"CRE": "intervencoes_plenario", "WQ": "perguntas_escritas", "OQ": "perguntas_orais",
            "REPORT-SHADOW": "shadow_reports", "COMPARL-SHADOW": "shadow_opinions"}
    out = {}
    for r in records(f):
        if r.get("mep_id") == MEP_ID:
            for k, name in keys.items():
                out[name] = sum(1 for it in (r.get(k) or []) if in_term(it))
            break
    if not out:
        raise RuntimeError("MEP não encontrado nas atividades")
    return out, modified

def count_amendments():
    f, modified = open_dump("ep_amendments.json.zst")      # emendas em comissão
    n = sum(1 for r in records(f)
            if MEP_ID in (r.get("meps") or []) and (r.get("date") or "")[:10] >= START)
    return n, modified

def http_date(s):
    try:
        return datetime.datetime.strptime(s, "%a, %d %b %Y %H:%M:%S %Z").date().isoformat()
    except Exception:
        return None

try:
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    last = state.get("verificado")
    if last and (datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None) - datetime.datetime.fromisoformat(last)).total_seconds() < 20 * 3600:
        print("Atividade: verificada há menos de 20 horas")
        sys.exit(0)

    cur = json.loads(OUT.read_text(encoding="utf-8"))
    act, mod = count_activities()
    new = dict(cur)
    for k, v in act.items():
        new[k] = max(int(cur.get(k, 0)), v)
    try:
        am, _ = count_amendments()
        new["emendas"] = max(int(cur.get("emendas", 0)), am)
    except Exception as exc:
        print("Emendas: sem alterações (", exc, ")")
    new["atualizado"] = http_date(mod) or datetime.date.today().isoformat()
except SystemExit:
    raise
except Exception as exc:
    print("Atividade: sem alterações (", exc, ")")
    sys.exit(0)

STATE.write_text(json.dumps({"verificado": datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None).isoformat()}), encoding="utf-8")
text = json.dumps(new, ensure_ascii=False, indent=2) + "\n"
if text != OUT.read_text(encoding="utf-8"):
    OUT.write_text(text, encoding="utf-8")
    print("Atividade atualizada:", new)
else:
    print("Atividade: sem mudanças")
