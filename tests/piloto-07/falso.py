"""o serviço do tempo, de mentira: as mesmas duas consultas do Open-Meteo, na máquina que hospeda a VM. O ensaio muda FALSO a cada cena"""
import json, threading, time, datetime as dt
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
CIDADES = [("São José do Vale do Rio Preto", "São José do Vale do Rio Preto", "Rio de Janeiro", "Brasil", -22.15139, -42.92444, "America/Sao_Paulo", 23), ("São José dos Campos", "São José dos Campos", "São Paulo", "Brasil", -23.17944, -45.88694, "America/Sao_Paulo", 27),
           ("São José", "São José", "Santa Catarina", "Brasil", -27.61361, -48.63028, "America/Sao_Paulo", 21), ("San José", "San José", "San José", "Costa Rica", 9.93333, -84.08333, "America/Costa_Rica", 19),
           ("Tóquio", "", "Tóquio", "Japão", 35.6895, 139.69171, "Asia/Tokyo", 8)]
SP = ("São Paulo", "São Paulo", "São Paulo", "Brasil", -23.5475, -46.63611, "America/Sao_Paulo", 24)
FALSO = {"modo": "bom", "demora": {}, "pedidos": [], "horas": 8, "codigos": [2, 2, 3, 3, 61, 95, 0, 0], "codigo": 2, "dia": None, "mexe": None}      # mexe(resposta): a cena altera o que quiser antes do envio
def previsao(q):
    la, lo = float(q["latitude"][0]), float(q["longitude"][0]); c = min([SP] + CIDADES, key=lambda c: abs(c[4] - la) + abs(c[5] - lo)); t = c[7]; fuso = 9 if "Tokyo" in c[6] else -6 if "Costa" in c[6] else -3
    agora = int(time.time()); h0 = agora - agora % 3600; meianoite = agora - (agora + fuso * 3600) % 86400; dia = (lambda s: int(6 <= (s // 3600 + fuso) % 24 < 18)) if FALSO["dia"] is None else (lambda s: FALSO["dia"])
    r = {"timezone": c[6], "utc_offset_seconds": fuso * 3600, "current": {"time": agora - agora % 900, "temperature_2m": t + .2, "weather_code": FALSO["codigo"], "is_day": dia(agora), "wind_speed_10m": 5.0, "wind_direction_10m": 90, "wind_gusts_10m": 9.0, "surface_pressure": 920.0, "relative_humidity_2m": 60, "apparent_temperature": t},
         "daily": {"time": [meianoite + 86400 * k for k in range(7)], "weather_code": [2] * 7, "temperature_2m_max": [t + 6.0] * 7, "temperature_2m_min": [t - 5.0] * 7, "wind_direction_10m_dominant": [90] * 7, "precipitation_probability_mean": [10] * 7}}
    if "hourly" in q and FALSO["horas"]:
        n = min(int(q.get("forecast_hours", ["168"])[0]), FALSO["horas"]); r["hourly"] = {"time": [h0 + 3600 * k for k in range(n)], "temperature_2m": [t + .2 - k for k in range(n)], "weather_code": FALSO["codigos"][:n], "is_day": [dia(h0 + 3600 * k) for k in range(n)]}
        if FALSO["modo"] == "furo": r["hourly"]["temperature_2m"][3] = None
        if FALSO["modo"] == "salto": [r["hourly"][k].pop(3) for k in r["hourly"]]
    if FALSO["mexe"]: FALSO["mexe"](r)
    return c, r
class P(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        u = urlparse(self.path); q = parse_qs(u.query); FALSO["pedidos"].append((round(time.time(), 1), u.path, {k: v[0] for k, v in q.items()})); m, cod = FALSO["modo"], 200
        if "search" in u.path:
            time.sleep(FALSO["demora"].get("busca:" + q.get("name", [""])[0], 0)); r = {"results": [{"name": c[0], "admin2": c[1], "admin1": c[2], "country": c[3], "latitude": c[4], "longitude": c[5]} for c in CIDADES + [SP] if q["name"][0].lower().replace("ã", "a").replace("é", "e")[:3] in c[0].lower().replace("ã", "a").replace("é", "e")]}
        else: c, r = previsao(q); time.sleep(FALSO["demora"].get(c[0], 0))
        if m == "erro": r, cod = {"error": True, "reason": "Minutely API request limit exceeded."}, 429
        if m == "erro200": r = {"error": True, "reason": "x"}
        b = b"<html>Entre na rede do hotel</html>" if m == "portal" else json.dumps(r).encode()
        try: self.send_response(cod); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
        except BrokenPipeError: pass
def ligar(porta=8100): s = ThreadingHTTPServer(("0.0.0.0", porta), P); threading.Thread(target=s.serve_forever, daemon=True).start(); return s
