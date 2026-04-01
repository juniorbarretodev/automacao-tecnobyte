# Automação Tecnobyte

Ferramenta para cadastro automático de produtos no Tecnobyte SAC a partir de planilhas Excel.

## Estrutura
```
automacao-tecnobyte/
├── main.py                          # Interface gráfica (.exe)
├── requirements.txt
├── assets/
│   ├── btn_novo.png                 # Screenshot do botão "+" do Tecnobyte
│   └── btn_salvar.png               # Screenshot do botão "✓" do Tecnobyte
├── scripts/
│   ├── read_excel.py                # Leitura da planilha
│   └── fill_tecnobyte.py            # RPA: preenche o Tecnobyte
└── .agent/skills/                   # Skills do Google Antigravity
    ├── ler_excel/SKILL.md
    └── operar_tecnobyte/SKILL.md
```

## Setup de desenvolvimento

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Capturar os screenshots dos botões do Tecnobyte (rodar uma vez)
python scripts/capture_assets.py

# 3. Rodar em modo desenvolvimento
python main.py
```

## Capturando os assets do Tecnobyte

Abra o Tecnobyte, vá em Produtos e rode:
```python
import pyautogui, time
time.sleep(3)  # tempo para você posicionar a janela
# Ajuste a região (x, y, largura, altura) para cada botão
pyautogui.screenshot("assets/btn_novo.png", region=(554, 169, 20, 20))
pyautogui.screenshot("assets/btn_salvar.png", region=(641, 169, 20, 20))
```

## Gerando o executável

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name AutomacaoTecnobyte main.py
```

O `.exe` ficará em `dist/AutomacaoTecnobyte.exe`.
Certifique-se de que a pasta `assets/` esteja no mesmo diretório do executável.

## Uso

1. Abrir o Tecnobyte SAC
2. Navegar para Produtos
3. Abrir `AutomacaoTecnobyte.exe`
4. Clicar em "Importar Excel" e selecionar a planilha
5. Clicar em "Cadastrar no Tecnobyte"

## Observações

- O Tecnobyte deve estar aberto e com a janela de Produtos visível antes de executar.
- Não mova o mouse durante a execução.
- Em caso de erro, mova o mouse para o canto superior esquerdo para interromper (failsafe).
