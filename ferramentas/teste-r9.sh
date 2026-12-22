#!/bin/bash
# SerraOS — teste físico da prova 0.6 (r9): cópia de segurança, medidas e conferência da volta.
#
#   bash teste-r9.sh antes            confere a base e guarda uma cópia independente (não muda nada)
#   bash teste-r9.sh repouso A1       custo parado (A1 = base, B = prova, A2 = base restaurada)
#   bash teste-r9.sh jogo A1          lê os registros do MangoHud feitos desde o repouso do bloco
#   bash teste-r9.sh conferir         compara o estado atual com a cópia de antes
#   bash teste-r9.sh relatorio        mostra tudo que foi registrado
#   bash teste-r9.sh recuperar        emergência: devolve a cópia (funciona até sem a tela gráfica)
#
# Não instala, não atualiza e não altera kernel, agendador, drivers, MangoHud ou jogo.
# Só "recuperar" escreve na configuração do Plasma. Rodar como o próprio usuário, sem sudo;
# "repouso" pede a senha uma vez, só para ler a memória do KWin (o sistema protege esse processo).
set -u
export LC_ALL=C.UTF-8
pasta="$HOME/SerraOS-r9"
rel="$pasta/registro.txt"
cfg="$HOME/.config"
dados_prova="$HOME/.local/share/serraos-prova-06"
estilo_prova=serraos-dock-indicadores
arquivos=(plasma-org.kde.plasma.desktop-appletsrc plasmashellrc plasmarc kdeglobals kwinrc
          kglobalshortcutsrc serraos-pure-glassrc serraos-topo-livrerc)

[ "$(id -u)" -eq 0 ] && { echo "Rode sem sudo, como o seu usuário."; exit 1; }
mkdir -p "$pasta"

# tudo que aparece na tela também vai para o registro (e para a serial, na VM de testes)
anotar() {
    if [ -w /dev/ttyS0 ]; then sed "s#$HOME#~#g" | tee -a "$rel" /dev/ttyS0
    else sed "s#$HOME#~#g" | tee -a "$rel"; fi
}
ler() { kreadconfig6 --file "$1" --group "$2" --key "$3" --default "${4:-}" 2>/dev/null; }
estilo() { ler plasmarc Theme name default; }
tema_modo() { if [ "$(ler kdeglobals KDE AutomaticLookAndFeel false)" = true ]; then echo automático; else echo fixo; fi; }
tema_atual() { case "$(ler kdeglobals KDE LookAndFeelPackage)" in *[dD]ark*|*escuro*) echo escuro ;; *) echo claro ;; esac; }
copia_inicial() { cat "$pasta/copia-inicial" 2>/dev/null; }

# resumo do layout: painéis, favoritos, papel de parede (sem o local do clima)
resumo_layout() {
    python3 - "$1" <<'PY'
import configparser, os, sys
c = configparser.RawConfigParser(strict=False, interpolation=None); c.optionxform = str
c.read(sys.argv[1], encoding="utf-8")
casa = os.path.expanduser("~")
def g(s, k, d=""): return c.get(s, k, fallback=d)
for s in c.sections():
    p = s.split("][")
    if len(p) != 2 or p[0] != "Containments": continue
    cid, plug = p[1], g(s, "plugin")
    if plug == "org.kde.panel":
        lugar = {"3": "topo", "4": "base"}.get(g(s, "location"), g(s, "location"))
        ids = [a for a in g(f"{s}][General", "AppletOrder").split(";") if a]
        print(f"painel {cid} ({lugar}): " + " | ".join(g(f"{s}][Applets][{a}", "plugin", "?") for a in ids))
        for a in ids:
            fav = g(f"{s}][Applets][{a}][Configuration][General", "launchers")
            if fav: print(f"favoritos da Dock: {fav}")
    elif plug in ("org.kde.plasma.folder", "org.kde.desktopcontainment"):
        img = g(f"{s}][Wallpaper][org.kde.image][General", "Image", "(padrão)")
        print(f"papel de parede: {g(s, 'wallpaperplugin', 'org.kde.image')} · {img.replace(casa, '~')}")
PY
}

estado_visual() {
    echo "estilo do Plasma: $(estilo)"
    echo "tema: $(tema_atual) · modo $(tema_modo)"
    echo "transparência da Central: $(ler serraos-pure-glassrc Materiais Transparencia '(padrão)')"
    echo "fonte do sistema: $(ler kdeglobals General font | cut -d, -f1,2)"
    echo "Super: $(ler kglobalshortcutsrc plasmashell 'activate application launcher' | cut -d, -f1 | tr '\t' ' ')"
    echo "canto superior esquerdo: '$(ler kwinrc ElectricBorders TopLeft)' (vazio = padrão)"
}

antes() {
    local ruim=0 v
    if [ -f "$dados_prova/ativo" ]; then
        echo "A prova está ativa neste momento. O 'antes' precisa ser feito com a base." | anotar; exit 1
    fi
    if [ -n "$(copia_inicial)" ]; then
        echo "Já existe uma cópia inicial: $(copia_inicial). Ela não será substituída." | anotar
    fi
    {
    echo; echo "===== r9 · antes ($(date '+%F %T')) ====="
    echo "== máquina"
    echo "processador: $(sed -n 's/^model name[^:]*: //p' /proc/cpuinfo | head -1)"
    echo "vídeo: $(lspci 2>/dev/null | grep -E 'VGA|3D|Display' | sed 's/^[^ ]* //')"
    echo "kernel: $(uname -r) · agendador: $(cat /sys/kernel/sched_ext/root/ops 2>/dev/null || echo padrão)"
    kscreen-doctor -o 2>/dev/null | sed 's/\x1b\[[0-9;]*m//g' | python3 -c "
import re, sys
for l in sys.stdin:
    l = l.strip()
    if l.startswith('Output'): print('tela:', ' '.join(l.split()[2:3]))
    m = re.search(r'(\d+x\d+@[\d.]+)\*', l)
    if m: print('modo em uso:', m.group(1))
    if l.startswith(('Scale', 'Vrr')): print(l)
"
    echo "== versões"
    pacman -Q serraos-pure-glass serraos-aparencia serraos-clima plasma-workspace plasma-desktop kwin libplasma \
        kdeplasma-addons qt6-base mesa mangohud 2>&1
    echo "prova: $(pacman -Q serraos-prova-06 2>/dev/null || echo 'não instalada')"
    echo "== estado"
    estado_visual
    resumo_layout "$cfg/plasma-org.kde.plasma.desktop-appletsrc"
    } 2>&1 | anotar

    # cópia independente, datada e conferida
    if [ -z "$(copia_inicial)" ]; then
        local c="$pasta/copia-$(date +%Y%m%d-%H%M%S)" f
        mkdir -p "$c"
        for f in "${arquivos[@]}"; do [ -f "$cfg/$f" ] && cp -a "$cfg/$f" "$c/$f"; done
        [ -d "$dados_prova/historico" ] && cp -a "$dados_prova/historico" "$c/historico-da-prova"
        tema_modo > "$c/modo-do-tema"
        (cd "$c" && sha256sum -- *rc > conferencia.sha256 && sha256sum --quiet -c conferencia.sha256) || ruim=1
        for f in plasma-org.kde.plasma.desktop-appletsrc plasmashellrc; do
            cmp -s "$cfg/$f" "$c/$f" || { echo "A cópia de $f não confere." | anotar; ruim=1; }
        done
        chmod -R a-w "$c"
        [ $ruim = 0 ] && echo "$c" > "$pasta/copia-inicial"
        echo "== cópia independente: $c ($([ $ruim = 0 ] && echo conferida || echo COM ERRO))" | anotar
    fi

    # condições para seguir
    {
    echo "== conferência"
    v=$(pacman -Q serraos-pure-glass 2>/dev/null | cut -d' ' -f2)
    [ "$v" = 0.5.12-1 ] || { echo "ATENÇÃO: Pure Glass $v (esperado 0.5.12-1)"; ruim=1; }
    v=$(pacman -Q serraos-aparencia 2>/dev/null | cut -d' ' -f2)
    [ "$v" = 0.2.1-1 ] || { echo "ATENÇÃO: Central de Aparência $v (esperado 0.2.1-1)"; ruim=1; }
    v=$(pacman -Q plasma-workspace 2>/dev/null | cut -d' ' -f2)
    case "$v" in 6.8.*) ;; *) echo "ATENÇÃO: Plasma $v (a prova foi feita no 6.8)"; ruim=1 ;; esac
    [ -f "$HOME/.local/share/serraos-pure-glass/ativo" ] || { echo "ATENÇÃO: o Pure Glass não está ativo"; ruim=1; }
    v=$(pacman -T 'kdeplasma-addons>=6.8' plasma-workspace plasma-desktop qt6-declarative kirigami kconfig \
        kcoreaddons kwindowsystem kunitconversion noto-fonts python qt6-wayland wayland serraos-clima 2>/dev/null | tr '\n' ' ')
    [ -z "$v" ] || echo "faltam pacotes de que a prova depende: $v"
    [ "$(df --output=avail -m "$HOME" | tail -1)" -gt 1024 ] || { echo "ATENÇÃO: menos de 1 GB livre"; ruim=1; }
    if [ $ruim = 0 ]; then echo "RESULTADO: pode seguir"; else echo "RESULTADO: PARE e mande esta tela para o Claude"; fi
    } 2>&1 | anotar
}

# o bloco pedido combina com o estado real?
conferir_bloco() {
    local ativa=não e
    [ -f "$dados_prova/ativo" ] && ativa=sim
    e=$(estilo)
    case "$1" in
        A1|A2)
            [ $ativa = não ] || { echo "PARE: a prova está ativa; o bloco $1 é com a base." | anotar; exit 1; }
            [ "$e" != "$estilo_prova" ] || { echo "PARE: o estilo dos indicadores ainda está em uso." | anotar; exit 1; } ;;
        B)
            [ $ativa = sim ] || { echo "PARE: a prova não está ativa; o bloco B é com a prova." | anotar; exit 1; }
            [ "$e" = "$estilo_prova" ] || { echo "PARE: o estilo em uso é '$e', não o dos indicadores." | anotar; exit 1; } ;;
        *) echo "Diga o bloco: A1, B ou A2."; exit 1 ;;
    esac
    [ "$(tema_modo)" = fixo ] || { echo "PARE: o tema está no automático; ele precisa estar fixo durante o teste." | anotar; exit 1; }
}

# lê um arquivo de /proc do processo; usa a senha já dada quando o dono do processo é protegido
proc_ler() { cat "/proc/$1/$2" 2>/dev/null || sudo -n cat "/proc/$1/$2" 2>/dev/null; }
memoria() { # PSS e privada em MB
    proc_ler "$1" smaps_rollup | awk '/^Pss:/{p=$2} /^Private_(Clean|Dirty):/{v+=$2}
        END{if (p) printf "PSS %.0f MB · privada %.0f MB", p/1024, v/1024; else printf "não medido"}'
}
cpu_ticks() { sed 's/^.*) //' "/proc/$1/stat" 2>/dev/null | awk '{print $12+$13}'; }
vram_processo() { # soma por cliente do driver (fdinfo do amdgpu)
    local pid=$1 dir="/proc/$1/fdinfo"
    { cat "$dir"/* 2>/dev/null || sudo -n sh -c "cat $dir/*" 2>/dev/null; } | awk '
        /^drm-client-id:/{c=$2} /^drm-(memory|resident)-vram:/{v[c]=$2; n=1}
        END{if (!n) {print "não medido"; exit} for (i in v) s+=v[i]; printf "%.0f MB\n", s/1024}'
}
vram_global() {
    local f
    for f in /sys/class/drm/card*/device/mem_info_vram_used; do
        [ -r "$f" ] && { awk '{printf "%.0f MB\n", $1/1048576}' "$f"; return; }
    done
    echo "não medido"
}
ocupacao() { awk '/^cpu /{print $2+$3+$4+$7+$8+$9, $2+$3+$4+$5+$6+$7+$8+$9}' /proc/stat; }

leitura() { # segundos de observação
    local s=$1 ps kw hz a1 a2 k1 k2 o1 o2
    hz=$(getconf CLK_TCK)
    ps=$(systemctl --user show -p MainPID --value plasma-plasmashell.service)
    kw=$(pgrep -u "$(id -u)" -x kwin_wayland | head -1)
    a1=$(cpu_ticks "$ps"); [ -n "$kw" ] && k1=$(cpu_ticks "$kw")
    read -r o1 t1 < <(ocupacao)
    sleep "$s"
    a2=$(cpu_ticks "$ps"); [ -n "$kw" ] && k2=$(cpu_ticks "$kw")
    read -r o2 t2 < <(ocupacao)
    echo "plasmashell: $(memoria "$ps") · CPU $(( (a2 - a1) * 1000 / hz )) ms em $s s · VRAM do processo $(vram_processo "$ps")"
    if [ -n "$kw" ]; then
        echo "kwin_wayland: $(memoria "$kw") · CPU $(( (k2 - k1) * 1000 / hz )) ms em $s s · VRAM do processo $(vram_processo "$kw")"
    else
        echo "kwin_wayland: não medido (processo não encontrado)"
    fi
    echo "VRAM em uso na placa inteira (amdgpu): $(vram_global)"
    echo "ocupação do processador inteiro: $(awk -v a="$o1" -v b="$o2" -v c="$t1" -v d="$t2" 'BEGIN{printf "%.1f%%", 100*(b-a)/(d-c)}')"
    if [ -f "$dados_prova/ativo" ]; then
        if clima_pronto "$ps"; then echo "clima da prova: carregado"; else echo "clima da prova: ainda não carregou"; fi
    fi
}
clima_pronto() { journalctl --user _PID="$1" -o cat --no-pager 2>/dev/null | grep -q "clima pronto"; }

repouso() {
    local b=$1 ps i
    conferir_bloco "$b"
    if ! sudo -n true 2>/dev/null; then
        echo "A senha é só para ler a memória do KWin."
        sudo -v || echo "Sem a senha, o KWin fica como 'não medido'."
    fi
    ps=$(systemctl --user show -p MainPID --value plasma-plasmashell.service)
    date +%s > "$pasta/inicio-$b"
    {
    echo; echo "===== r9 · repouso $b ($(date '+%F %T')) ====="
    echo "tempo desde que o PC ligou: $(awk '{printf "%d min", $1/60}' /proc/uptime) · kernel $(uname -r)"
    echo "estilo $(estilo) · tema $(tema_atual) ($(tema_modo)) · prova $([ -f "$dados_prova/ativo" ] && echo ativa || echo desativada)"
    } | anotar
    echo "Agora não mexa no mouse nem no teclado por 2 minutos."
    for i in 75 60 45 30 15; do echo "  estabilizando… faltam $i s"; sleep 15; done
    leitura 45 2>&1 | anotar
    if [ "$b" = B ] && ! clima_pronto "$ps"; then
        echo "O clima ainda não carregou; esperando até 90 s para uma leitura extra. Continue sem mexer."
        for i in $(seq 1 18); do clima_pronto "$ps" && break; sleep 5; done
        { echo "-- leitura extra ($(clima_pronto "$ps" && echo 'depois de o clima carregar' || echo 'o clima não carregou em 90 s'))"; } | anotar
        sleep 15
        leitura 45 2>&1 | anotar
    fi
    sudo -k
    echo "Pronto. Pode mexer no PC."
}

jogo() {
    local b=$1
    conferir_bloco "$b"
    [ -f "$pasta/inicio-$b" ] || { echo "Faça antes: bash teste-r9.sh repouso $b"; exit 1; }
    python3 - "$b" "$(cat "$pasta/inicio-$b")" "$pasta" <<'PY' 2>&1 | anotar
import csv, glob, json, os, re, shutil, statistics as st, sys
bloco, inicio, pasta = sys.argv[1], int(sys.argv[2]), sys.argv[3]
casa = os.path.expanduser("~")
padrao = re.compile(r"_\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d\.csv$")
logs = sorted((f for f in glob.glob(os.path.join(casa, "*.csv")) if padrao.search(f) and os.path.getmtime(f) >= inicio), key=os.path.getmtime)
destino = os.path.join(pasta, "jogo-" + bloco); os.makedirs(destino, exist_ok=True)
print(f"\n===== r9 · jogo {bloco} =====")
def num(x):
    try: return float(x)
    except ValueError: return None
for f in logs:
    with open(f, encoding="utf-8", errors="replace") as h: linhas = h.read().splitlines()
    k = next((i for i, l in enumerate(linhas) if l.startswith("fps,frametime")), None)
    r = f[:-4] + "_summary.csv"
    for a in (f, r):
        if os.path.exists(a): shutil.move(a, destino)
    if k is None: print("arquivo sem quadros:", os.path.basename(f))
def medir(f):
    with open(f, encoding="utf-8", errors="replace") as h: linhas = h.read().splitlines()
    k = next((i for i, l in enumerate(linhas) if l.startswith("fps,frametime")), None)
    if k is None: return None
    q = [d for d in csv.DictReader(linhas[k:]) if num(d.get("frametime") or "") and num(d["frametime"]) > 0]
    if len(q) < 100: return None
    t = [num(d["frametime"]) for d in q]; o = sorted(t); n = len(o)
    piores = o[-max(1, n // 100):]
    med = st.median(o)
    col = lambda c: [v for v in (num(d.get(c) or "") for d in q) if v is not None]
    return dict(arquivo=os.path.basename(f), quadros=n, duracao=sum(t) / 1000, media=1000 * n / sum(t),
        low1=1000 / (sum(piores) / len(piores)), p99=o[min(n - 1, int(round(0.99 * n + 0.5)) - 1)],
        lentos=sum(v > max(2.5 * med, 33.3) for v in t), maior=o[-1],
        gpu=max(col("gpu_temp") or [0]), cpu=max(col("cpu_temp") or [0]), carga=st.mean(col("gpu_load") or [0]))
res = [m for m in (medir(f) for f in sorted(glob.glob(os.path.join(destino, "*.csv")), key=os.path.getmtime) if not f.endswith("_summary.csv")) if m]
if not res:
    print("Nenhum registro do MangoHud encontrado depois do repouso deste bloco."); sys.exit()
print("passagem | duração | quadros | FPS médio | 1% low | p99 | quadros lentos | maior quadro | GPU máx | CPU máx | uso da GPU")
for i, m in enumerate(res, 1):
    print(f"{bloco}-{i} | {m['duracao']:.1f} s | {m['quadros']} | {m['media']:.1f} | {m['low1']:.1f} | {m['p99']:.2f} ms | {m['lentos']} | {m['maior']:.1f} ms | {m['gpu']:.0f} °C | {m['cpu']:.0f} °C | {m['carga']:.0f}%")
for nome, k in (("FPS médio", "media"), ("1% low", "low1"), ("p99 (ms)", "p99")):
    v = [m[k] for m in res]
    print(f"{nome}: mediana {st.median(v):.2f} · intervalo {min(v):.2f} a {max(v):.2f} ({len(v)} passagens)")
print("definições: 1% low = FPS da média do 1% de quadros mais lentos; p99 = tempo que 99% dos quadros não passam; quadro lento = acima de 33,3 ms e de 2,5× a mediana")
json.dump(res, open(os.path.join(pasta, f"jogo-{bloco}.json"), "w"), ensure_ascii=False, indent=1)
PY
}

conferir() {
    local c; c=$(copia_inicial)
    [ -n "$c" ] || { echo "Não há cópia inicial."; exit 1; }
    {
    echo; echo "===== r9 · conferência da volta ($(date '+%F %T')) ====="
    echo "prova: $([ -f "$dados_prova/ativo" ] && echo ATIVA || echo desativada)"
    if (cd "$c" && sha256sum --quiet -c conferencia.sha256 2>/dev/null); then echo "cópia inicial íntegra: sim"; else echo "cópia inicial íntegra: NÃO"; fi
    if diff <(resumo_layout "$c/plasma-org.kde.plasma.desktop-appletsrc") <(resumo_layout "$cfg/plasma-org.kde.plasma.desktop-appletsrc") > /tmp/r9-dif; then
        echo "painéis, miniaplicativos, favoritos e papel de parede: iguais a antes"
    else
        echo "DIFERENTE de antes (< antes, > agora):"; cat /tmp/r9-dif
    fi
    rm -f /tmp/r9-dif
    comparar() { # nome arquivo grupo chave
        local x y
        x=$(kreadconfig6 --file "$c/$2" --group "$3" --key "$4" 2>/dev/null); y=$(kreadconfig6 --file "$cfg/$2" --group "$3" --key "$4" 2>/dev/null)
        if [ "$x" = "$y" ]; then echo "$1: igual (${y:-padrão})"; else echo "$1: DIFERENTE (antes '${x:-padrão}', agora '${y:-padrão}')"; fi
    }
    comparar "estilo do Plasma" plasmarc Theme name
    comparar "transparência da Central" serraos-pure-glassrc Materiais Transparencia
    comparar "texto do sistema" kdeglobals General font
    comparar "canto superior esquerdo" kwinrc ElectricBorders TopLeft
    comparar "Super" kglobalshortcutsrc plasmashell 'activate application launcher' | tr '\t' ' '
    comparar "tema automático" kdeglobals KDE AutomaticLookAndFeel
    [ -d "$dados_prova/historico" ] && echo "histórico da prova: $dados_prova/historico"
    echo "cópia independente: $c"
    } 2>&1 | anotar
}

recuperar() {
    local c f; c=$(copia_inicial)
    [ -n "$c" ] || { echo "Não há cópia inicial."; exit 1; }
    (cd "$c" && sha256sum --quiet -c conferencia.sha256) || { echo "A cópia não confere; não vou usá-la."; exit 1; }
    systemctl --user stop plasma-plasmashell.service
    # guarda o estado atual à parte antes de trocar
    local g="$pasta/antes-de-recuperar-$(date +%Y%m%d-%H%M%S)"; mkdir -p "$g"
    for f in plasma-org.kde.plasma.desktop-appletsrc plasmashellrc plasmarc serraos-topo-livrerc; do
        [ -f "$cfg/$f" ] && cp -a "$cfg/$f" "$g/$f"
        if [ -f "$c/$f" ]; then install -m600 "$c/$f" "$cfg/$f"; else rm -f "$cfg/$f"; fi
    done
    [ -f "$dados_prova/ativo" ] && mv "$dados_prova/ativo" "$g/prova-ativo"
    [ -f "$dados_prova/estilo-anterior" ] && mv "$dados_prova/estilo-anterior" "$g/estilo-anterior"
    systemctl --user start plasma-plasmashell.service
    echo "Recuperado a partir de $c. O estado de antes ficou em $g. Reinicie o PC." | anotar
}

case "${1:-}" in
    antes) antes ;;
    repouso) repouso "${2:-}" ;;
    jogo) jogo "${2:-}" ;;
    conferir) conferir ;;
    relatorio) cat "$rel" ;;
    recuperar) recuperar ;;
    *) sed -n '4,9s/^# *//p' "$0"; exit 1 ;;
esac
