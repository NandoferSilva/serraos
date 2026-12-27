"""O que os ensaios da rodada 2 têm em comum (as funções vêm da rodada 1)."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
s = open(os.path.join(AQUI, "..", "min-01", "prova.py")).read()
exec(compile(s[:s.index("preparar(com_prova=False)")].replace("os.path.abspath(__file__)", "os.path.join(AQUI, 'x')"), "min-01", "exec"))
sys.path.insert(0, AQUI)
from midia import *

def tudo(rot=""):
    vm("test -s ~/leitor.py || cat > ~/leitor.py <<'P'\n" + LEITOR + "\nP", mostra=False)
    try: d = json.loads(vm("python3 ~/leitor.py", mostra=False)[1].splitlines()[-1])
    except Exception as e: log("leitor:", e); return {"sessoes": [], "fluxos": []}
    if rot:
        log("==", rot)
        for x in d["sessoes"]: log("   sessão", json.dumps(x, ensure_ascii=False))
        for x in d["fluxos"]: log("   fluxo ", json.dumps(x, ensure_ascii=False))
        for x in consulta('for (const w of workspace.windowList()) if (w.normalWindow && w.resourceClass.indexOf("plasmashell") < 0) SAI([w.pid, w.resourceClass, w.caption, w.minimized, w.active].join(" | "));'): log("   janela", x)
        log("   páginas", {k: pagina(k) for k in PAG if pagina(k)})
    return d
import json
URL = "http://10.0.2.2:8098/midia.html?"
def fx_preparar():
    vm("""mkdir -p ~/ff ~/ff2; for p in ff ff2; do cat > ~/$p/user.js <<'J'
user_pref("browser.aboutwelcome.enabled", false);
user_pref("browser.startup.homepage_override.mstone", "ignore");
user_pref("startup.homepage_welcome_url", "");
user_pref("browser.shell.checkDefaultBrowser", false);
user_pref("datareporting.policy.dataSubmissionEnabled", false);
user_pref("datareporting.policy.dataSubmissionPolicyBypassNotification", true);
user_pref("termsofuse.bypassNotification", true);
user_pref("browser.tabs.warnOnClose", false);
user_pref("browser.warnOnQuit", false);
user_pref("browser.sessionstore.resume_from_crash", false);
user_pref("toolkit.startup.max_resumed_crashes", -1);
user_pref("media.autoplay.default", 0);
user_pref("media.autoplay.blocking_policy", 0);
J
done; pacman -Q firefox haruna pipewire pipewire-pulse mpv plasma-browser-integration 2>&1""")
def fx(url, espera=9, perfil="ff"): abrir(f"firefox --profile /home/teste/{perfil} --new-window '{url}'"); time.sleep(espera)
def fx_fim(): vm("pkill -x firefox; sleep 3; pkill -9 -x firefox; pkill -f firefox", mostra=False); time.sleep(3)
import urllib.parse
def pag(n, t, v="", capa=""): return URL + urllib.parse.urlencode({"n": n, "t": t, "v": v, "capa": capa})
def abrir_haruna(arq, espera=9): abrir(f"haruna {arq}"); time.sleep(espera)
def haruna_fim(): vm("pkill haruna", mostra=False); time.sleep(3)
def sessao(d, parte): return [x for x in d["sessoes"] if parte in x["nome"]]
