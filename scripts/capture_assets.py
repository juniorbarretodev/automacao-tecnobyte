"""
Execute esse script UMA VEZ com o Tecnobyte aberto na tela de Produtos.
Ele captura os screenshots dos botões necessários para o RPA.

Ajuste as regiões (x, y, largura, altura) conforme a posição na sua tela.
Use uma ferramenta como o Paint ou o Snipping Tool para descobrir as coordenadas.
"""
import pyautogui
import os
import time
import pygetwindow as gw

os.makedirs("assets", exist_ok=True)

print("Tentando focar na janela do Tecnobyte...")
windows = [w for w in gw.getAllWindows() if ('tecnobyte' in w.title.lower() or 'sac' in w.title.lower() or 'produtos' in w.title.lower()) and 'automacao' not in w.title.lower() and 'antigravity' not in w.title.lower() and 'code' not in w.title.lower()]
if windows:
    win = windows[0]
    try:
        if win.isMinimized:
            win.restore()
        win.activate()
        time.sleep(2)
        print(f"Foco na janela: {win.title}")
    except Exception as e:
        print(f"Erro ao focar: {e}")
else:
    print("Nenhuma janela com 'Tecnobyte' ou 'SAC' encontrada. Use os 5 segundos...")
    time.sleep(5)

# Tire um screenshot completo primeiro para ver as coordenadas
tela = pyautogui.screenshot()
tela.save("assets/tela_completa.png")
print("Screenshot completo salvo em assets/tela_completa.png")
print("Abra a imagem, identifique as coordenadas dos botões e ajuste abaixo.")

# ⚠️  AJUSTE ESTAS REGIÕES conforme a posição dos botões na sua tela
# Formato: (x_inicio, y_inicio, largura, altura)
# Botão "+" (novo registro) — barra de ferramentas do Tecnobyte
REGIAO_BTN_NOVO              = (557, 210, 24, 24)
# Botão "✓" (salvar/postar) — barra de ferramentas do Tecnobyte
REGIAO_BTN_SALVAR            = (648, 210, 24, 24)

pyautogui.screenshot("assets/btn_novo.png",   region=REGIAO_BTN_NOVO)
pyautogui.screenshot("assets/btn_salvar.png", region=REGIAO_BTN_SALVAR)

print(" Assets capturados:")
print("  assets/btn_novo.png")
print("  assets/btn_salvar.png")
print("Verifique se as imagens estão corretas antes de rodar a automação.")
