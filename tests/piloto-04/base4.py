#!/usr/bin/env python3
"""Piloto 04: o que os ensaios dos controles têm em comum. Só na VM, com dados fictícios: a base é a 0.7.13-1 publicada, com tudo que está ligado no PC."""
import os, sys, json, re, shlex, time
from urllib.parse import quote
AQ4 = os.path.dirname(os.path.abspath(__file__)); P3_ = os.path.join(AQ4, "..", "piloto-03", "prova.py"); F3_ = open(P3_).read()
exec(compile(F3_[:F3_.index("\npreparar(com_prova=False)")], P3_, "exec"))
VO, BT, NM, BR = "org.kde.plasma.volume", "org.kde.plasma.bluetooth", "org.kde.plasma.networkmanagement", "org.kde.plasma.brightness"
NOMES4 = {VO: "volume", BT: "bluetooth", NM: "redes", BR: "brilho"}; WEB = "http://10.0.2.2:8099"
PAINEL = (2060, 0, 2560, 1100)
from PIL import ImageChops, ImageFilter
def igual(a, b, cx=None, tol=8):
    """a foto inteira, já recortada ou não: até a 0.7.15-1 o recorte caía fora da foto já recortada, e a conta dava sempre zero. O Plasma às vezes desenha o texto com a cor dos subpixels e às vezes sem, na mesma versão: compara-se o cinza, um pouco desfocado"""
    x, y = [Image.open(f"previa/r07-7-{n}.png").convert("L") for n in (a, b)]
    if x.size != y.size: return 10**6, f"tamanhos {x.size} {y.size}"
    if cx and x.size == (500, 1100): cx = (max(0, cx[0] - 2060), cx[1], cx[2] - 2060, cx[3])      # o canto da bandeja, já recortado
    if cx: x, y = x.crop(cx), y.crop(cx)
    d = ImageChops.difference(*[i.filter(ImageFilter.GaussianBlur(1.5)) for i in (x, y)]); n = sum(d.histogram()[tol + 1:]); return n, f"maior diferença {d.getextrema()[1]}, pixels acima de {tol}: {n}, onde {d.point(lambda v: 255 if v > tol else 0).getbbox()}, de {x.size}"
NS5 = [0]
def S5(codigo, espera=0.2, vezes=15):
    """roda um trecho dentro do Plasma, com a sonda S, e devolve o que ele devolver"""
    NS5[0] += 1; n = NS5[0]; c = quote(codigo, safe="")
    vm("cat > /tmp/s5.js <<'J'\npanels().forEach(function (p) { p.widgets(\"org.serraos.sonda5\").forEach(function (w) { w.currentConfigGroup = [\"General\"]; w.writeConfig(\"comando\", \"%d;%s\"); }); });\nJ\nexport XDG_RUNTIME_DIR=/run/user/$(id -u); dbus-send --session --print-reply --dest=org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript \"string:$(cat /tmp/s5.js)\"" % (n, c), mostra=False)
    for _ in range(vezes):
        time.sleep(espera); r = vm(f"journalctl --user -b --no-pager -o cat | grep -a 'SONDA5 #{n} →' | tail -n 1", mostra=False)[1]
        if "→" in r:
            r = r.split("→", 1)[1].strip().replace("¶", "\n")
            if r.startswith("ERRO"): log("sonda:", r, codigo[:200])
            try: return json.loads(r)
            except ValueError: return r
    log("sonda sem resposta:", codigo[:200]); return None
def abrir4(i, e=1.4): r = S5(f'const a = S.achar("{i}"); if (!a) return "sem miniaplicativo"; a.expanded = true; return "ok"'); time.sleep(e); return r
def fechar4(): S5('S.bandeja.systemTrayState.expanded = false; return "ok"'); time.sleep(0.6)
def P4(n, e=0.4, cx=PAINEL): foto(n, e); recortar(n, cx)
def longe4(): mover(1240, 1030); time.sleep(0.08); mover(1200, 1000); time.sleep(0.3)      # dois pontos: repetir a mesma posição não gera movimento, e o realce de antes ficava
def onde4(cond, base="S.popup().mainItem"):
    """o centro do primeiro item à vista que satisfaz a condição (em x)"""
    r = S5(f'const i = S.busca({base}, (x) => S.vista(x) && ({cond})); return i ? S.ret(i) : null'); return (round(r[0] + r[2] / 2), round(r[1] + r[3] / 2)) if isinstance(r, list) else None
def toca4(cond, e=0.7, **k): p = onde4(cond, **k); clicar(*p) if p else log("não achei:", cond); time.sleep(e); return p
def texto_150(liga):
    ui(('kwriteconfig6 --file kdeglobals --group General --key font --notify "Inter,15,-1,5,400,0,0,0,0,0,0,0,0,0,0,1"; ' if liga else "kwriteconfig6 --file kdeglobals --group General --key font --notify --delete; ") + PLASMA, mostra=False); time.sleep(20); fixar(); ui(DESF.format("loadEffect"), mostra=False); time.sleep(1.5); longe4()
def prova4(a): r = ui("serraos-pure-glass controles " + a, 60)[1]; time.sleep(3); return r
def diario4(f=""): return [x for x in vm("journalctl --user -b --no-pager -o cat | grep -a 'serraos-controles:'", mostra=False)[1].splitlines() if f in x]
def erros4c(): return vm("journalctl --user -b --no-pager -o cat | grep -a -E 'org.serraos.controles|serraos/controles|PainelControles|Moldura.qml|serraos-controles: (sem|não|como)|sem os controles' | grep -v -a -E 'passada|SONDA5|loaded library|checking directory|looking at|Found metadata|keys|systemd|COMMAND|pacman' | sort | uniq -c | sort -rn | head -25", mostra=False)[1].strip()
CAND4 = os.environ.get("CAND4", "0.7.18-1")
def transf4(): ui("for x in 'Primeiro texto de teste' 'Segundo texto, um pouco mais comprido, para a lista'; do busctl --user call org.kde.klipper /klipper org.kde.klipper.klipper setClipboardContents s \"$x\"; sleep 0.4; done", mostra=False)       # vazia, a área de transferência nem abre
def candidata4(): return vm(f"cd ~ && curl -fsSO {WEB}/serraos-pure-glass-{CAND4}-x86_64.pkg.tar.zst && sudo pacman -U --noconfirm serraos-pure-glass-{CAND4}-x86_64.pkg.tar.zst 2>&1 | tail -n 3; pacman -Q serraos-pure-glass; pacman -Qq | grep prova", 120)[1]
def sessao4(): novo_login(); audio4(); time.sleep(1); tocar4(); time.sleep(3); assentar(); transf4()
def cenario4(com=True):
    """tudo no lugar: a base do PC, som, Wi-Fi e Bluetooth de teste, a sonda, e a candidata atualizada por cima da 0.7.13-1"""
    base_pc(); wifi4(); vm("printf 'serraos.controles=true\n' >> ~/.config/QtProject/qtlogging.ini"); PL_('panels().forEach(function (p) { if (p.location === "top") p.addWidget("org.serraos.sonda5"); });'); time.sleep(3)
    if com: r = candidata4(); confere(f"a candidata {CAND4} por cima da publicada, sem pacote de prova", f"serraos-pure-glass {CAND4}" in r and "prova" not in r, r)
    sessao4()
def base_pc():
    """como o PC está hoje"""
    preparar(com_prova=False); som(); papel(MANTIQUEIRA); fixar()
    for a in ("central", "miniaturas", "bandeja"): log(ui(f"serraos-pure-glass {a} ativar", 120)[1]); time.sleep(16)
    ui("serraos-pure-glass indicadores ativar", 60); acento(CORES4["dourado"]); nivel("medium"); tema("escuro")
    vm(f"cd ~; for f in bluez_falso.py rfkfalso.py janelas.qml; do curl -fsS {WEB}/$f -o $f; done; curl -fsS {WEB}/ferramentas.tar | tar x -C /tmp; mkdir -p ~/.local/share/plasma/plasmoids; curl -fsS {WEB}/sonda5.tar | tar x -C ~/.local/share/plasma/plasmoids; sudo pacman -S --noconfirm --needed python-dbus python-gobject 2>&1 | tail -n 1")
    vm("sudo cp /tmp/ferr/rfk.so /usr/lib/rfk.so; sudo systemctl mask --now bluetooth; sudo systemd-run --collect -q --unit=rfkfalso python3 /home/teste/rfkfalso.py; mkdir -p ~/.config/systemd/user/plasma-plasmashell.service.d; printf '[Service]\\nEnvironment=LD_PRELOAD=/usr/lib/rfk.so\\n' > ~/.config/systemd/user/plasma-plasmashell.service.d/rfk.conf; systemctl --user daemon-reload; systemctl is-active rfkfalso")
    log(bluez4(3))
def bluez4(n): return vm(f"sudo systemctl stop bluezfalso 2>/dev/null; sudo systemd-run --collect -q --unit=bluezfalso python3 /home/teste/bluez_falso.py {n}; sleep 4; systemctl is-active bluezfalso || sudo journalctl -u bluezfalso -b --no-pager -o cat | tail -n 6", 60, True)[1]
REDES4 = (("Casa da Serra", 1), ("Casa da Serra 5 GHz", 1), ("Estúdio", 1), ("Visitantes", 0), ("Pousada Vale das Araucárias", 1))
def wifi4(ligada="Casa da Serra"):
    """rádios simulados pelo próprio kernel (mac80211_hwsim): a conversa de Wi-Fi é a verdadeira, e as redes têm nomes inventados. A rede da VM, por cabo, fica como está"""
    vm(f"sudo pacman -S --noconfirm --needed hostapd iw dnsmasq 2>&1 | tail -n 1; curl -fsS {WEB}/mac80211_hwsim.ko -o ~/hwsim.ko; sudo mkdir -p /etc/NetworkManager/conf.d; printf '[keyfile]\nunmanaged-devices=interface-name:wlan1;interface-name:wlan2;interface-name:wlan3;interface-name:wlan4;interface-name:wlan5\n' | sudo tee /etc/NetworkManager/conf.d/teste.conf >/dev/null; sudo nmcli general reload; sudo modprobe -a cfg80211 mac80211; sudo insmod ~/hwsim.ko radios=6 || sudo dmesg | tail -n 5; sleep 2; iw dev | grep Interface")
    c = "; ".join(f"printf 'interface=wlan{k + 1}\ndriver=nl80211\nssid={n}\nutf8_ssid=1\nhw_mode=g\nchannel={1 + 5 * (k % 3)}\n" + ("wpa=2\nwpa_key_mgmt=WPA-PSK\nrsn_pairwise=CCMP\nwpa_passphrase=pinhao-da-serra\n" if pw else "") + f"' | sudo tee /root/ap{k + 1}.conf >/dev/null" for k, (n, pw) in enumerate(REDES4))
    vm(c + "; sudo systemd-run --collect -q --unit=pontos hostapd /root/ap1.conf /root/ap2.conf /root/ap3.conf /root/ap4.conf /root/ap5.conf; sleep 4; systemctl is-active pontos || sudo journalctl -u pontos --no-pager -o cat | tail -n 8; sudo ip addr add 10.77.0.1/24 dev wlan1; sudo ip addr add 10.78.0.1/24 dev wlan3; sudo systemd-run --collect -q --unit=enderecos dnsmasq -k -C /dev/null --port=0 -i wlan1 -i wlan3 --bind-interfaces --dhcp-range=10.77.0.10,10.77.0.50 --dhcp-range=10.78.0.10,10.78.0.50 --dhcp-option=3 --dhcp-option=6; sudo nmcli device wifi rescan ifname wlan0; sleep 5; nmcli -f SSID,SIGNAL,SECURITY device wifi list")
    if ligada: vm(f"sudo nmcli device wifi connect '{ligada}' password pinhao-da-serra ifname wlan0; nmcli -t -f DEVICE,STATE,CONNECTION device | head -4")
def audio4():
    """três saídas e duas entradas com nomes de aparelho, e dois aplicativos tocando"""
    vm("pactl unload-module module-null-sink; sleep 1; for x in 'ryzen|Ryzen HD Audio Controller Estéreo analógico' 'dell|Navi 31 HDMI/DP (HDMI 4) [DELL S2721DGF]' 'fone|Philips TAH1108'; do pactl load-module module-null-sink sink_name=${x%%|*} \"sink_properties='device.description=\\\"${x#*|}\\\" node.virtual=false'\"; done; "
       "for x in 'mic|Microfone frontal' 'fonemic|Philips TAH1108'; do pactl load-module module-null-sink media.class=Audio/Source/Virtual sink_name=${x%%|*} \"sink_properties='device.description=\\\"${x#*|}\\\" node.virtual=false'\"; done; sleep 1; pactl set-default-sink fone; for s in ryzen dell fone; do pactl set-sink-volume $s 40%; done; pactl set-default-source mic; pactl list short sinks; pactl list short sources")
def tocar4():
    vm("python3 - <<'P'\nimport wave,struct,math\nw=wave.open('/home/teste/tom.wav','wb'); w.setparams((2,2,44100,0,'NONE','')); w.writeframes(b''.join(struct.pack('<hh',*(2*[int(4000*math.sin(i*.06))])) for i in range(44100*20))); w.close()\nP\n"
       "for x in 'Navegador|web-browser' 'Música da serra|multimedia-player'; do systemd-run --user --collect -q bash -c \"while true; do PULSE_PROP='application.name=\\\"${x%%|*}\\\" application.icon_name=${x#*|}' paplay --client-name='${x%%|*}' ~/tom.wav; done\"; done; sleep 2; pactl list sink-inputs | grep -E 'application.name|Volume|Mute|Mudo'")
