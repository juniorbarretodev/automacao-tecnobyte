import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading
import os
import sys

# Garante que o diretório raiz do projeto esteja no path do Python
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)
from scripts.read_excel import ler_produtos
from scripts.fill_tecnobyte import cadastrar_produto
from dotenv import load_dotenv

load_dotenv()


class App:
    arquivo_excel: str | None
    label_arquivo: tk.Label
    tree: ttk.Treeview
    log: tk.Text
    btn_executar: tk.Button

    def __init__(self, root):
        self.root = root
        self.root.title("Automação Tecnobyte")
        self.root.geometry("650x650")
        self.root.minsize(620, 550)
        self.root.resizable(True, True)
        self.arquivo_excel = None
        
        # Inicializa atributos para evitar erros de estática/tipagem
        from typing import Any, cast
        self.label_arquivo = cast(tk.Label, None)
        self.tree = cast(ttk.Treeview, None)
        self.log = cast(tk.Text, None)
        self.btn_executar = cast(tk.Button, None)
        
        self._build_ui()

    def _build_ui(self):
        # Cabeçalho
        tk.Label(
            self.root,
            text="Automação de Cadastro de Produtos",
            font=("Segoe UI", 14, "bold"),
            pady=14,
        ).pack()

        # Importar Excel
        frame_excel = tk.LabelFrame(self.root, text="Arquivo Excel de Produtos", padx=10, pady=8)
        frame_excel.pack(fill="x", padx=20, pady=(0, 10))
        self.label_arquivo = tk.Label(
            frame_excel, text="Nenhum arquivo selecionado", fg="gray", font=("Segoe UI", 10)
        )
        self.label_arquivo.pack(side="left", padx=(0, 8))
        tk.Button(frame_excel, text="Importar Excel", command=self._importar_excel).pack(side="right")

        # Preview da planilha
        frame_preview = tk.LabelFrame(self.root, text="Pré-visualização dos produtos", padx=10, pady=8)
        frame_preview.pack(fill="both", expand=True, padx=20, pady=(0, 10))
        cols = ("Código", "Descrição", "Preço custo", "Preço venda", "Fabricante")
        self.tree = ttk.Treeview(frame_preview, columns=cols, show="headings", height=7)
        for col in cols:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=108, anchor="center")
        self.tree.pack(fill="both", expand=True)

        # Log
        frame_log = tk.LabelFrame(self.root, text="Log de execução", padx=10, pady=6)
        frame_log.pack(fill="x", padx=20, pady=(0, 10))
        self.log = tk.Text(frame_log, height=5, state="disabled", font=("Consolas", 9))
        self.log.pack(fill="x")

        # Botão executar
        self.btn_executar = tk.Button(
            self.root,
            text="▶  Cadastrar no Tecnobyte",
            font=("Segoe UI", 11, "bold"),
            bg="#1a73e8",
            fg="white",
            padx=16,
            pady=8,
            command=self._executar,
        )
        self.btn_executar.pack(pady=(0, 14))

    def _importar_excel(self):
        path = filedialog.askopenfilename(
            title="Selecione o arquivo Excel",
            filetypes=[("Excel", "*.xlsx *.xls")],
        )
        if not path:
            return
        self.arquivo_excel = path
        nome = os.path.basename(path)
        self.label_arquivo.config(text=nome, fg="black")
        self._preencher_preview(path)

    def _preencher_preview(self, path):
        for item in self.tree.get_children():
            self.tree.delete(item)
        try:
            produtos = ler_produtos(path)
            for p in produtos:
                self.tree.insert(
                    "",
                    "end",
                    values=(
                        p.get("codigo", ""),
                        p.get("descricao", "")[:30],
                        p.get("preco_custo", ""),
                        p.get("preco_venda", ""),
                        p.get("fabricante", ""),
                    ),
                )
        except Exception as e:
            messagebox.showerror("Erro ao ler Excel", str(e))

    def _log(self, msg):
        self.log.config(state="normal")
        self.log.insert("end", msg + "\n")
        self.log.see("end")
        self.log.config(state="disabled")

    def _executar(self):
        if not self.arquivo_excel:
            messagebox.showwarning("Atenção", "Importe um arquivo Excel primeiro.")
            return
        self.btn_executar.config(state="disabled", text="Executando...")
        threading.Thread(target=self._rodar_automacao, daemon=True).start()

    def _rodar_automacao(self):
        def ui_log(msg):
            self.root.after(0, lambda: self._log(msg))
        def ui_error(msg):
            self.root.after(0, lambda: messagebox.showerror("Erro", msg))
        def ui_reset():
            self.root.after(0, lambda: self.btn_executar.config(state="normal", text="▶  Cadastrar no Tecnobyte"))

        try:
            print("Iniciando leitura do Excel na thread paralela...")
            if self.arquivo_excel is None:
                raise ValueError("Caminho do arquivo Excel é nulo.")
            produtos = ler_produtos(self.arquivo_excel)
            ui_log(f"✔ {len(produtos)} produto(s) lido(s) do Excel.")
            for i, produto in enumerate(produtos, 1):
                ui_log(f"   Cadastrando no Tecnobyte: {produto['descricao'][:40]}...")
                cadastrar_produto(produto, primeiro=(i == 1))
                ui_log(f"   ✔ {produto['descricao'][:40]} cadastrado.")
            ui_log("✔ Todos os produtos cadastrados com sucesso!")
        except Exception as e:
            import traceback
            traceback.print_exc()
            ui_log(f"✘ Erro fatal: {e}")
            ui_error(str(e))
        finally:
            ui_reset()


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
