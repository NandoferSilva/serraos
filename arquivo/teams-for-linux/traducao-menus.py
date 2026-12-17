#!/usr/bin/env python3
"""SerraOS: o teams-for-linux não tem traduções; os menus (o da bandeja e o da janela) e as
caixas de "Sair" e "Sobre" estão escritos em inglês no código. Troca só os textos mostrados.
    traducao-menus.py <pasta do app.asar extraído>"""
import pathlib, re, sys

raiz = pathlib.Path(sys.argv[1]) / "app" / "menus"
rotulos = {
    "Open": "Abrir", "Join Meeting": "Entrar em reunião", "Return to Teams": "Voltar ao Teams",
    "Quick Chat": "Chat rápido", "Refresh": "Recarregar", "Check for Updates": "Procurar atualizações",
    "Hide": "Ocultar", "Debug": "Depuração", "Open DevTools": "Ferramentas de desenvolvedor",
    "Open GPU Info": "Informações da GPU", "About": "Sobre", "Quit (Clear Storage)": "Sair e apagar os dados",
    "Quit": "Sair", "Settings": "Configurações", "Save": "Salvar", "Restore": "Restaurar",
    "Show Updated Config…": "Mostrar configuração atual…", "Open config file": "Abrir arquivo de configuração",
    "Open config folder": "Abrir pasta de configuração", "App Icon": "Ícone do app",
    "Choose App Icon…": "Escolher ícone…", "Also use it for the taskbar and launcher": "Usar também na barra de tarefas e no menu",
    "Reset to default": "Voltar ao padrão", "Notifications": "Notificações",
    "Disable All Notifications": "Desativar todas as notificações",
    "Disable Notifications Sound": "Sem som nas notificações",
    "Disable Sound when Not Available (e.g: busy, in a call)": "Sem som quando não estiver disponível (ocupado, em chamada)",
    "Disables Window Flash on New Notifications": "Não piscar a janela em notificações novas",
    "Disable Badge Count": "Sem contador de não lidas", "Urgency": "Urgência", "Low": "Baixa",
    "Normal": "Normal", "Critical": "Crítica", "None": "Nenhum", "Default": "Padrão", "Custom": "Personalizado",
    "Built-in": "Embutido", "Theme": "Tema", "Open themes folder": "Abrir pasta de temas",
    "Custom CSS file": "Arquivo CSS personalizado", "Video": "Vídeo",
    "Force toggle controls for all video elements": "Forçar controles em todos os vídeos",
    "Force enable PiP mode for shared screen": "Forçar janela flutuante na tela compartilhada",
    "Writing Languages": "Idiomas de escrita", "Add to dictionary": "Adicionar ao dicionário", "Copy": "Copiar",
    "Profiles": "Perfis", "Switch to": "Mudar para", "Manage profiles…": "Gerenciar perfis…",
    "Add profile…": "Adicionar perfil…", "(no profiles configured)": "(nenhum perfil configurado)",
    "Help": "Ajuda", "Online Documentation": "Documentação online",
    "Teams for Linux Documentation": "Documentação do Teams for Linux", "Github Project": "Projeto no GitHub",
    "Microsoft Teams Support": "Suporte do Microsoft Teams",
}
extras = [
    ('{ role: "resetZoom" }', '{ role: "resetZoom", label: "Tamanho original" }'),
    ('{ role: "zoomIn" }', '{ role: "zoomIn", label: "Aumentar" }'),
    ('{ role: "zoomOut" }', '{ role: "zoomOut", label: "Diminuir" }'),
    ('{ role: "togglefullscreen" }', '{ role: "togglefullscreen", label: "Tela cheia" }'),
    ('buttons: ["Yes", "No"],\n        title: "Quit",', 'buttons: ["Sim", "Não"],\n        title: "Sair",'),
    ('"Are you sure you want to clear the storage before quitting? If you have clearStorageData set in the config, it will use that configuration."',
     '"Apagar os dados do Teams (login, cache) antes de sair? Na próxima vez será preciso entrar de novo."'),
    ('buttons: ["OK"],\n      title: "About",', 'buttons: ["OK"],\n      title: "Sobre",'),
]

total = 0
for arq in sorted(raiz.glob("*.js")):
    texto = original = arq.read_text(encoding="utf-8")
    texto = re.sub(r'label: "([^"]+)"', lambda m: f'label: "{rotulos.get(m.group(1), m.group(1))}"', texto)
    for de, para in extras:
        texto = texto.replace(de, para)
    if texto != original:
        total += sum(1 for a, b in zip(original.splitlines(), texto.splitlines()) if a != b)
        arq.write_text(texto, encoding="utf-8")

menu = (raiz / "appMenu.js").read_text(encoding="utf-8")
for esperado in ('label: "Abrir"', 'label: "Sair"', 'label: "Configurações"', 'label: "Tamanho original"'):
    assert esperado in menu, f"tradução não aplicada: {esperado}"
print(f"menus traduzidos: {total} linhas")
