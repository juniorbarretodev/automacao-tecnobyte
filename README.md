# 🚀 Automação Tecnobyte SAC

[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-0056D2?style=for-the-badge&logo=automation&logoColor=white)](https://pyautogui.readthedocs.io/)
[![openpyxl](https://img.shields.io/badge/openpyxl-217346?style=for-the-badge&logo=microsoft-excel&logoColor=white)](https://openpyxl.readthedocs.io/)
[![PyInstaller](https://img.shields.io/badge/PyInstaller-FFD43B?style=for-the-badge&logo=python&logoColor=3776AB)](https://pyinstaller.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

## 📝 O Problema Real
No dia a dia operacional de empresas que utilizam o ERP **Tecnobyte SAC**, o cadastro manual de centenas de produtos é uma tarefa exaustiva, lenta e altamente suscetível a erros de digitação (preços errados, códigos GTIN inválidos, etc.). 

Esta ferramenta resolve esse problema automatizando o preenchimento de campos diretamente na interface do software, lendo os dados de uma planilha Excel e garantindo precisão e velocidade no processo de inventário.

![Demo](assets/demo.gif)

---

## 🛠️ Tecnologias
- **Python 3**: Linguagem base do projeto.
- **PyAutoGUI**: Biblioteca de RPA para interação com a interface gráfica (cliques, digitação).
- **openpyxl**: Manipulação e leitura de arquivos `.xlsx`.
- **Tkinter**: Interface gráfica (GUI) para facilitar o uso por usuários não técnicos.
- **PyInstaller**: Empacotamento do projeto em um executável autônomo.

---

## ⚙️ Como Funciona
O fluxo de automação é simples e eficiente:
1. **Leitura**: O script lê a planilha Excel fornecida.
2. **Identificação**: Localiza os botões "Novo" e "Salvar" no Tecnobyte SAC via reconhecimento de imagem (`opencv`/`pyautogui`).
3. **Preenchimento**: Percorre cada linha da planilha, clica em "Novo", preenche os campos (GTIN, Descrição, Preços, Categoria) e clica em "Salvar".
4. **Failsafe**: Implementado sistema de segurança que interrompe a execução se o mouse for movido para o canto superior esquerdo da tela.

---

## 🚀 Instalação

### Pré-requisitos
- Python 3.10 ou superior instalado.
- Tecnobyte SAC instalado e configurado na tela de "Produtos".

### Passo a Passo
1. Clone o repositório:
   ```bash
   git clone https://github.com/juniorbarretodev/automacao-tecnobyte.git
   cd automacao-tecnobyte
   ```

2. Crie um ambiente virtual (opcional mas recomendado):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute a aplicação:
   ```bash
   python main.py
   ```

---

## 📦 Como gerar o .exe
Para distribuir a ferramenta para máquinas que não possuem Python instalado:

1. Instale o PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Gere o executável:
   ```bash
   pyinstaller --onefile --windowed --name AutomacaoTecnobyte --add-data "assets;assets" main.py
   ```
O arquivo será gerado na pasta `dist/`.

---

## ⚠️ Observações Importantes
- **Resolução de Tela**: A automação depende do reconhecimento de imagem dos botões. Se os ícones no seu Tecnobyte forem diferentes, use o script `scripts/capture_assets.py` para atualizar as imagens na pasta `assets/`.
- **Janela Ativa**: O Tecnobyte SAC deve estar aberto e visível antes de iniciar o processo de cadastro.
- **Não Interferência**: Não mova o mouse ou use o teclado enquanto o bot estiver preenchendo os dados.
- **Segurança**: Caso precise parar a automação imediatamente, **arraste o mouse para o canto superior esquerdo** da tela.

---

## 📜 Licença
Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes (ou consulte o resumo abaixo).

---
*Desenvolvido por [Junior Barreto](https://github.com/juniorbarretodev)*
