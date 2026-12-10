import tkinter as tk
from tkinter import ttk, messagebox
from src.modelo import Equipamento
from src.dao import EquipamentoDAO
from src.excecoes import ConexaoBancoError, EquipamentoNaoEncontradoError


class AppManutencao:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("SCMI - Sistema de Controle de Manutenção Industrial (Metalúrgica Nordeste S.A.)")
        self.root.geometry("860x560")
        self.root.resizable(False, False)

        self.dao = EquipamentoDAO()
        self.id_selecionado = None

        self._construir_interface()
        self.carregar_tabela()

    def _construir_interface(self):
        # --- Frame 1: Formulário ---
        frame_form = ttk.LabelFrame(self.root, text="Dados do Equipamento", padding=15)
        frame_form.pack(fill="x", padx=15, pady=10)

        ttk.Label(frame_form, text="Código Patrimônio (Ex: MAQ-001):").grid(row=0, column=0, sticky="w", pady=5)
        self.entry_codigo = ttk.Entry(frame_form, width=25)
        self.entry_codigo.grid(row=0, column=1, sticky="w", padx=10, pady=5)

        ttk.Label(frame_form, text="Nome do Equipamento:").grid(row=0, column=2, sticky="w", pady=5)
        self.entry_nome = ttk.Entry(frame_form, width=35)
        self.entry_nome.grid(row=0, column=3, sticky="w", padx=10, pady=5)

        ttk.Label(frame_form, text="Setor:").grid(row=1, column=0, sticky="w", pady=5)
        self.entry_setor = ttk.Entry(frame_form, width=25)
        self.entry_setor.grid(row=1, column=1, sticky="w", padx=10, pady=5)

        ttk.Label(frame_form, text="Status:").grid(row=1, column=2, sticky="w", pady=5)
        self.combo_status = ttk.Combobox(
            frame_form,
            values=Equipamento.STATUS_VALIDOS,
            state="readonly",
            width=32
        )
        self.combo_status.set("Operacional")
        self.combo_status.grid(row=1, column=3, sticky="w", padx=10, pady=5)

        # --- Frame 2: Botões CRUD ---
        frame_botoes = ttk.Frame(self.root)
        frame_botoes.pack(fill="x", padx=15, pady=5)

        ttk.Button(frame_botoes, text="Salvar (Novo)", command=self.salvar).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Atualizar", command=self.atualizar).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Excluir", command=self.excluir).pack(side="left", padx=5)
        ttk.Button(frame_botoes, text="Limpar Campos", command=self.limpar_campos).pack(side="left", padx=5)

        # --- Frame 3: Busca ---
        frame_busca = ttk.LabelFrame(self.root, text="Pesquisar Equipamentos", padding=10)
        frame_busca.pack(fill="x", padx=15, pady=10)

        ttk.Label(frame_busca, text="Código ou Setor:").pack(side="left", padx=5)
        self.entry_busca = ttk.Entry(frame_busca, width=35)
        self.entry_busca.pack(side="left", padx=5)

        ttk.Button(frame_busca, text="Buscar", command=self.buscar).pack(side="left", padx=5)
        ttk.Button(frame_busca, text="Mostrar Todos", command=self.carregar_tabela).pack(side="left", padx=5)

        # --- Frame 4: Tabela (Treeview) ---
        frame_tabela = ttk.Frame(self.root)
        frame_tabela.pack(fill="both", expand=True, padx=15, pady=10)

        colunas = ("id", "codigo", "nome", "setor", "status")
        self.tree = ttk.Treeview(frame_tabela, columns=colunas, show="headings", height=12)

        self.tree.heading("id", text="ID")
        self.tree.heading("codigo", text="Código Patrimônio")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("setor", text="Setor")
        self.tree.heading("status", text="Status")

        self.tree.column("id", width=50, anchor="center")
        self.tree.column("codigo", width=140, anchor="center")
        self.tree.column("nome", width=280, anchor="w")
        self.tree.column("setor", width=180, anchor="w")
        self.tree.column("status", width=140, anchor="center")

        scrollbar = ttk.Scrollbar(frame_tabela, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.tree.bind("<<TreeviewSelect>>", self.ao_selecionar_linha)

    def carregar_tabela(self, lista_equipamentos=None):
        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            if lista_equipamentos is None:
                lista_equipamentos = self.dao.listar_todos()

            for eq in lista_equipamentos:
                self.tree.insert("", "end", values=(eq.id, eq.codigo_patrimonio, eq.nome, eq.setor, eq.status))
        except ConexaoBancoError as erro:
            messagebox.showerror("Erro de Conexão", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro Inesperado", str(erro))

    def ao_selecionar_linha(self, event):
        selecionado = self.tree.selection()
        if not selecionado:
            return

        valores = self.tree.item(selecionado[0], "values")
        self.id_selecionado = int(valores[0])

        self.entry_codigo.delete(0, tk.END)
        self.entry_codigo.insert(0, valores[1])

        self.entry_nome.delete(0, tk.END)
        self.entry_nome.insert(0, valores[2])

        self.entry_setor.delete(0, tk.END)
        self.entry_setor.insert(0, valores[3])

        self.combo_status.set(valores[4])

    def salvar(self):
        try:
            equipamento = Equipamento(
                codigo_patrimonio=self.entry_codigo.get(),
                nome=self.entry_nome.get(),
                setor=self.entry_setor.get(),
                status=self.combo_status.get(),
            )
            self.dao.cadastrar(equipamento)
            messagebox.showinfo("Sucesso", "Equipamento cadastrado com sucesso!")
            self.limpar_campos()
            self.carregar_tabela()
        except ValueError as erro:
            messagebox.showwarning("Validação", str(erro))
        except ConexaoBancoError as erro:
            messagebox.showerror("Erro de Conexão", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro ao Salvar", str(erro))

    def atualizar(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Aviso", "Selecione um equipamento na tabela para atualizar.")
            return

        try:
            equipamento = Equipamento(
                id=self.id_selecionado,
                codigo_patrimonio=self.entry_codigo.get(),
                nome=self.entry_nome.get(),
                setor=self.entry_setor.get(),
                status=self.combo_status.get(),
            )
            self.dao.atualizar(equipamento)
            messagebox.showinfo("Sucesso", "Equipamento atualizado com sucesso!")
            self.limpar_campos()
            self.carregar_tabela()
        except ValueError as erro:
            messagebox.showwarning("Validação", str(erro))
        except EquipamentoNaoEncontradoError as erro:
            messagebox.showwarning("Não Encontrado", str(erro))
        except ConexaoBancoError as erro:
            messagebox.showerror("Erro de Conexão", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro ao Atualizar", str(erro))

    def excluir(self):
        if self.id_selecionado is None:
            messagebox.showwarning("Aviso", "Selecione um equipamento na tabela para excluir.")
            return

        confirmar = messagebox.askyesno(
            "Confirmar Exclusão",
            f"Deseja realmente excluir o equipamento '{self.entry_nome.get()}'?"
        )
        if not confirmar:
            return

        try:
            self.dao.excluir(self.id_selecionado)
            messagebox.showinfo("Sucesso", "Equipamento excluído com sucesso!")
            self.limpar_campos()
            self.carregar_tabela()
        except EquipamentoNaoEncontradoError as erro:
            messagebox.showwarning("Não Encontrado", str(erro))
        except ConexaoBancoError as erro:
            messagebox.showerror("Erro de Conexão", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro ao Excluir", str(erro))

    def buscar(self):
        termo = self.entry_busca.get()
        if not termo.strip():
            self.carregar_tabela()
            return

        try:
            resultados = self.dao.buscar_por_codigo_ou_setor(termo)
            self.carregar_tabela(resultados)
        except EquipamentoNaoEncontradoError as erro:
            messagebox.showinfo("Busca", str(erro))
            self.carregar_tabela([])
        except ConexaoBancoError as erro:
            messagebox.showerror("Erro de Conexão", str(erro))
        except Exception as erro:
            messagebox.showerror("Erro na Busca", str(erro))

    def limpar_campos(self):
        self.id_selecionado = None
        self.entry_codigo.delete(0, tk.END)
        self.entry_nome.delete(0, tk.END)
        self.entry_setor.delete(0, tk.END)
        self.combo_status.set("Operacional")
        self.tree.selection_remove(self.tree.selection())


if __name__ == "__main__":
    janela = tk.Tk()
    app = AppManutencao(janela)
    janela.mainloop()