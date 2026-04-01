import pyautogui
import pygetwindow as gw
import time


# Intervalo entre ações (segundos) — aumentar se o Tecnobyte for lento
DELAY = 0.1

# Mapeamentos de nomes para IDs no Tecnobyte
MAP_FABRICANTES = {
    "HP": "1",
    "Epson": "2",
    "Brother": "3",
    "Canon": "4"
}

MAP_GRUPOS = {
    "Impressoras": "1"  # Ajuste conforme o cadastro real no seu Tecnobyte
}

pyautogui.FAILSAFE = True  # Mover mouse pro canto superior esquerdo encerra o bot


def _focar_tecnobyte():
    """Traz a janela do Tecnobyte para frente."""
    janelas = [w for w in gw.getAllWindows() if ('tecnobyte' in w.title.lower() or 'sac' in w.title.lower() or 'produtos' in w.title.lower()) and 'automacao' not in w.title.lower() and 'antigravity' not in w.title.lower() and 'code' not in w.title.lower()]
    if not janelas:
        raise RuntimeError(
            "Janela do Tecnobyte não encontrada. "
            "Abra o programa e deixe a tela de Produtos visível antes de executar."
        )
    janela = janelas[0]
    try:
        if janela.isMinimized:
            janela.restore()
        janela.activate()
    except Exception as e:
        print(f"Aviso ao focar janela: {e}")
    time.sleep(0.2)


def _clicar_imagem(imagem: str, confianca: float = 0.85, timeout: int = 6):
    """Aguarda e clica numa imagem na tela. Tenta várias vezes com confiança decrescente."""
    inicio = time.time()
    tentativa = 1
    while time.time() - inicio < timeout:
        try:
            # Tenta encontrar a imagem. Se falhar, pyautogui levanta ImageNotFoundException (nas versões novas)
            pos = pyautogui.locateCenterOnScreen(imagem, confidence=confianca)
            if pos:
                pyautogui.click(pos)
                time.sleep(DELAY)
                return
        except (pyautogui.ImageNotFoundException, Exception):
            # Se não achou com a confiança alta, tenta baixar um pouco a confiança após algumas tentativas
            if tentativa > 3:
                confianca = max(0.6, confianca - 0.05)
        
        tentativa += 1
        time.sleep(0.2)

    raise RuntimeError(
        f"Imagem não encontrada: {imagem}. \n"
        "DICA: Verifique se o Tecnobyte está visível ou use o script 'capture_assets.py' para atualizar os prints."
    )


def _digitar(texto: str):
    """Limpa o campo atual e digita o texto."""
    if not texto and texto != 0:
        return
    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.1)
    pyautogui.press("backspace")
    time.sleep(0.1)
    pyautogui.typewrite(str(texto), interval=0.02)
    time.sleep(DELAY)


def _tab():
    pyautogui.press("tab")
    time.sleep(DELAY)


def valida_gtin(codigo: str) -> bool:
    """
    Valida se o código GTIN (EAN-8, EAN-12, EAN-13, EAN-14) é válido.
    Usa o algoritmo de dígito verificador padrão.
    """
    if not codigo or not str(codigo).isdigit():
        return False
    
    codigo = str(codigo)
    if len(codigo) not in [8, 12, 13, 14]:
        return False

    # Algoritmo de cálculo do dígito verificador (EAN)
    # Inverte os dígitos (exceto o último) e multiplica por 3, 1, 3, 1...
    corpo = codigo[:-1]
    digito_verificador_real = int(codigo[-1])
    
    soma = 0
    for i, digito in enumerate(reversed(corpo)):
        peso = 3 if i % 2 == 0 else 1
        soma += int(digito) * peso
    
    digito_calculado = (10 - (soma % 10)) % 10
    
    return digito_calculado == digito_verificador_real


def cadastrar_produto(produto: dict, primeiro: bool = False):
    """
    Preenche o formulário de cadastro de produto no Tecnobyte SAC.

    IMPORTANTE: O Tecnobyte deve estar aberto com a janela de Produtos visível
    e um novo registro em branco pronto para preenchimento (botão + clicado).

    Os locateOnScreen usam screenshots dos botões salvos na pasta /assets.
    Substitua os arquivos de imagem pelos screenshots reais do seu Tecnobyte.
    """
    _focar_tecnobyte()

    if not primeiro:
        _clicar_imagem("assets/btn_novo.png")
        time.sleep(0.2)


    # --- Linha superior ---
    # Código (campo 1 — Tab para avançar)
    _digitar(produto.get("codigo", ""))
    _tab()

    # Tipo (dropdown — Tab para avançar sem alterar se vazio)
    _tab()

    # GTIN
    gtin = str(produto.get("gtin", "")).strip()
    if gtin and valida_gtin(gtin):
        _digitar(gtin)
    else:
        if gtin:
            print(f"AVISO: GTIN '{gtin}' inválido para o produto '{produto.get('descricao', 'Sem descrição')}'. Pulando campo.")
        # Se vazio ou inválido, apenas pula o campo
    _tab()

    # Referência
    _digitar(produto.get("referencia", ""))
    _tab()

    # Localização
    _digitar(produto.get("localizacao", ""))
    _tab()

    # --- Descrição e Unidade ---
    _digitar(produto.get("descricao", ""))
    _tab()

    _digitar(produto.get("unidade", "UN"))
    _tab()

    # --- Complemento e Preços ---
    _digitar(produto.get("complemento", ""))
    _tab()

    _digitar(produto.get("preco_custo", ""))
    _tab()

    _digitar(produto.get("markup", ""))
    _tab()

    _digitar(produto.get("preco_venda", ""))
    _tab()

    # Ativo (campo toggle — pula com Tab)
    _tab()

    # --- Aba Principal: Fabricante e Grupo ---
    # Fabricante
    fabricante_nome = produto.get("fabricante", "")
    fabricante_id = MAP_FABRICANTES.get(str(fabricante_nome).strip(), str(fabricante_nome).strip())
    
    # 1. Pular para o Fabricante (Saindo do Ativo)
    print("   [TAB] Saindo do Ativo para o Fabricante ID...")
    _tab() 
    time.sleep(0.3) 
    
    print(f"   [DIGITANDO FABRICANTE] ID: '{fabricante_id}'")
    _digitar(fabricante_id)
    time.sleep(0.2)
    
    # 2. Pular para o Grupo
    print("   [TAB] Saindo do Fabricante para o Grupo ID...")
    _tab() 
    time.sleep(0.3) 
    
    # Grupo
    grupo_nome = produto.get("grupo", "")
    grupo_id = MAP_GRUPOS.get(str(grupo_nome).strip(), str(grupo_nome).strip())
    
    print(f"   [DIGITANDO GRUPO] ID: '{grupo_id}'")
    _digitar(grupo_id)
    time.sleep(0.2)
    
    # 3. Pular para o Estoque
    print("   [TAB] Saindo do Grupo para o Estoque...")
    _tab() 
    time.sleep(0.3) 
    
    # --- Estoque ---
    estoque = produto.get("estoque", "0")
    print(f"   [DIGITANDO ESTOQUE] Valor: '{estoque}'")
    _digitar(estoque)
    _tab()

    _digitar(produto.get("estoque_disponivel", "0"))
    _tab()

    _digitar(produto.get("estoque_minimo", "0"))
    _tab()

    # --- Peso ---
    _digitar(produto.get("peso_liquido", "0"))
    _tab()

    _digitar(produto.get("peso_bruto", "0"))
    _tab()

    # --- Outros ---
    _digitar(produto.get("comissao", "0"))
    _tab()

    # Escala relevante (dropdown — pula)
    _tab()

    # --- Salvar registro ---
    print("   [CLICAR] Salvando produto...")
    _clicar_imagem("assets/btn_salvar.png")
    time.sleep(0.5)


