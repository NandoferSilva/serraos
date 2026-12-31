#!/usr/bin/env python3
"""Uma pasta de mentira para o Dolphin copiar no ritmo do teste: WebDAV só neste computador (127.0.0.1), só leitura, com um arquivo de zeros que não existe no disco.
uso: lento.py PORTA MEGABYTES ARQUIVO_DO_RITMO ARQUIVO_DE_SINAL. O ritmo (MB por segundo) é lido do arquivo durante a cópia; o sinal aparece quando ela começa. Sai sozinho depois de 45 minutos."""
import http.server, os, socket, sys, threading, time
porta, mb, fr, fs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]; TAM = mb << 20; NOME = "arquivo-de-teste.bin"
def ritmo():
    try: return max(0.01, float(open(fr).read()))
    except (OSError, ValueError): return 0.1
def item(caminho, pasta):
    tipo = "<D:resourcetype><D:collection/></D:resourcetype>" if pasta else f"<D:resourcetype/><D:getcontentlength>{TAM}</D:getcontentlength><D:getcontenttype>application/octet-stream</D:getcontenttype>"
    return f"<D:response><D:href>{caminho}</D:href><D:propstat><D:prop>{tipo}<D:getlastmodified>Tue, 29 Dec 2026 12:00:00 GMT</D:getlastmodified></D:prop><D:status>HTTP/1.1 200 OK</D:status></D:propstat></D:response>"
class P(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def log_message(self, *a): pass
    def corpo(self): n = int(self.headers.get("Content-Length") or 0); self.rfile.read(n) if n else None
    def fim(self, c, corpo=b"", **h):
        self.send_response(c)
        for k, v in h.items(): self.send_header(k.replace("_", "-"), v)
        self.send_header("Content-Length", str(len(corpo))); self.end_headers(); self.wfile.write(corpo)
    def do_OPTIONS(self): self.corpo(); self.fim(200, DAV="1", Allow="OPTIONS, GET, HEAD, PROPFIND")
    def do_PROPFIND(self):
        self.corpo(); raiz = self.path.rstrip("/") == ""
        if not raiz and self.path != "/" + NOME: return self.fim(404)
        l = item("/", True) + (item("/" + NOME, False) if self.headers.get("Depth", "1") != "0" else "") if raiz else item("/" + NOME, False)
        self.fim(207, f'<?xml version="1.0" encoding="utf-8"?><D:multistatus xmlns:D="DAV:">{l}</D:multistatus>'.encode(), Content_Type='application/xml; charset="utf-8"')
    def cabeca(self):
        if self.path != "/" + NOME: self.fim(404); return False
        self.send_response(200); self.send_header("Content-Type", "application/octet-stream"); self.send_header("Content-Length", str(TAM)); self.end_headers(); return True
    def do_HEAD(self): self.cabeca()
    def do_GET(self):
        # pouca coisa guardada no caminho: ao pausar, a cópia para mesmo
        self.connection.setsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF, 64 << 10)
        if not self.cabeca(): return
        p = b"\0" * (16 << 10); falta = TAM; mandou = 0; quando = time.monotonic()
        try:
            while falta > 0:
                self.wfile.write(p[:falta]); falta -= len(p); mandou += len(p)
                # o Dolphin espia o começo do arquivo para saber o tipo; cópia de verdade passa disso
                if mandou == 512 << 10: open(fs, "w").close()
                quando = max(quando + len(p) / (ritmo() * (1 << 20)), time.monotonic() - 0.2); time.sleep(max(0, quando - time.monotonic()))
        except OSError: self.close_connection = True
threading.Timer(2700, lambda: os._exit(0)).start()
http.server.ThreadingHTTPServer(("127.0.0.1", porta), P).serve_forever()
