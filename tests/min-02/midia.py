"""Servidor das páginas de teste e leituras do que toca de verdade: páginas, sessões MPRIS e fluxos de som."""
import http.server, json, os, threading, time, urllib.parse
AQUI = os.path.dirname(os.path.abspath(__file__))
PAG = {}
class H(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def do_GET(self):
        u = urllib.parse.urlparse(self.path); q = dict(urllib.parse.parse_qsl(u.query))
        if u.path == "/e":
            PAG[q["n"]] = dict(q, quando=time.time()); self.send_response(204); self.send_header("Content-Length", "0"); self.end_headers(); return
        f = os.path.join(AQUI, os.path.basename(u.path))
        if not os.path.isfile(f): self.send_response(404); self.send_header("Content-Length", "0"); self.end_headers(); return
        d = open(f, "rb").read(); t = "video/webm" if f.endswith("webm") else "image/png" if f.endswith("png") else "text/html; charset=utf-8"; r = self.headers.get("Range")
        try:
            if r:
                a, b = r.split("=")[1].split("-"); a = int(a or 0); b = int(b) if b else len(d) - 1
                self.send_response(206); self.send_header("Content-Range", f"bytes {a}-{b}/{len(d)}"); d = d[a:b + 1]
            else: self.send_response(200)
            self.send_header("Content-Type", t); self.send_header("Accept-Ranges", "bytes"); self.send_header("Content-Length", str(len(d))); self.end_headers(); self.wfile.write(d)
        except (BrokenPipeError, ConnectionResetError): pass
S = http.server.ThreadingHTTPServer(("0.0.0.0", 8098), H); S.daemon_threads = True
threading.Thread(target=S.serve_forever, daemon=True).start()

def pagina(n):
    """o estado real da página: tempo do vídeo e se está parado; None se ela não fala há 4 s"""
    p = PAG.get(n)
    return None if not p or time.time() - p["quando"] > 4 else {"t": float(p["t"]), "parado": p["p"] == "1", "vol": float(p["vol"]), "mudo": p["m"] == "1", "i": int(p["i"]), "ant": int(p["ant"]), "prox": int(p["prox"])}
def anda(n, s=2.2):
    """(avançou?, antes, depois)"""
    a = pagina(n); time.sleep(s); b = pagina(n)
    return (None if not a or not b else abs(b["t"] - a["t"]) > 0.6), a and round(a["t"], 1), b and round(b["t"], 1)
LEITOR = r'''
import json, subprocess
def c(*a):
    r = subprocess.run(a, capture_output=True, text=True); return r.stdout
nomes = [l.split()[0] for l in c("busctl", "--user", "--no-legend", "list").splitlines() if l.startswith("org.mpris.MediaPlayer2.")]
S = []
for n in nomes:
    d = {"nome": n[23:]}
    try: d["pid"] = int(c("busctl", "--user", "call", "org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus", "GetConnectionUnixProcessID", "s", n).split()[1])
    except Exception: d["pid"] = None
    for i, ps in (("org.mpris.MediaPlayer2.Player", ("PlaybackStatus", "CanControl", "CanPlay", "CanPause", "CanGoPrevious", "CanGoNext", "Volume")), ("org.mpris.MediaPlayer2", ("DesktopEntry",))):
        for p in ps:
            v = c("busctl", "--user", "--json=short", "get-property", n, "/org/mpris/MediaPlayer2", i, p)
            try: d[p] = json.loads(v)["data"]
            except Exception: d[p] = None
    v = c("busctl", "--user", "--json=short", "get-property", n, "/org/mpris/MediaPlayer2", "org.mpris.MediaPlayer2.Player", "Metadata")
    try: m = json.loads(v)["data"]; d["titulo"] = m.get("xesam:title", {}).get("data"); d["url"] = m.get("xesam:url", {}).get("data"); d["arte"] = bool(m.get("mpris:artUrl", {}).get("data")); d["kdepid"] = m.get("kde:pid", {}).get("data")
    except Exception: pass
    S.append(d)
F = []
try: L = json.loads(c("pactl", "-f", "json", "list", "sink-inputs"))
except Exception: L = []
try: C = {str(x["index"]): x.get("properties", {}) for x in json.loads(c("pactl", "-f", "json", "list", "clients"))}
except Exception: C = {}
for f in L:
    p = f.get("properties", {}); v = list(f.get("volume", {}).values())
    cl = C.get(str(f.get("client")), {}); pid = p.get("application.process.id") or cl.get("application.process.id"); pai = None
    try: pai = int(open(f"/proc/{pid}/stat").read().rsplit(")", 1)[1].split()[1])
    except Exception: pass
    F.append({"n": f["index"], "app": p.get("application.name"), "pid": int(pid) if pid else None, "pai": pai, "midia": p.get("media.name"), "cliente": {k: cl.get(k) for k in ("application.process.id", "pipewire.sec.pid", "application.name")}, "corked": f.get("corked"), "mudo": f.get("mute"), "vol": v[0]["value_percent"] if v else None})
print(json.dumps({"sessoes": S, "fluxos": F}, ensure_ascii=False))
'''
