import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
from tkinter import ttk 

# 1. LÓGICA DE DADOS (Estoque)

estoque = []

def adicionar_produto(nome, quantidade, preco):
    """Adiciona um novo produto ao estoque."""
    produto = {
        'nome': nome,
        'quantidade': quantidade,
        'preco': preco
    }
    estoque.append(produto)

def consultar_estoque():
    """Retorna a lista completa do estoque."""
    return estoque

def atualizar_quantidade(nome, quantidade_adicional):
    """Atualiza a quantidade de um produto existente."""
    for produto in estoque:
        # Faz a comparação insensível a maiúsculas/minúsculas
        if produto['nome'].lower() == nome.lower(): 
            produto['quantidade'] += quantidade_adicional
            return True
    return False

def remover_produto(nome):
    """Remove um produto do estoque pelo nome."""
    global estoque
    # Cria uma nova lista com todos os produtos, exceto o que deve ser removido (busca case-insensitive)
    novo_estoque = [produto for produto in estoque if produto['nome'].lower() != nome.lower()]
    
    if len(novo_estoque) < len(estoque):
        estoque = novo_estoque
        return True
    return False

# Função de Relatório
def calcular_valor_total_estoque():
    """Calcula o valor monetário total de todo o estoque (Qtd * Preço)."""
    valor_total = 0
    for produto in estoque:
        valor_total += produto['quantidade'] * produto['preco']
    return valor_total

# FUNÇÕES DE INTERFACE (Tkinter)

def salvar_produto(nome, quantidade_str, preco_str, janela_pai):
    """Pega dados da interface, valida e adiciona o produto."""
    
    if not nome or not quantidade_str or not preco_str:
        messagebox.showerror("Erro", "Todos os campos são obrigatórios.")
        return
        
    try:
        quantidade = int(quantidade_str)
        preco = float(preco_str.replace(',', '.')) 
        
        adicionar_produto(nome, quantidade, preco) 
        messagebox.showinfo("Sucesso", f"Produto '{nome}' adicionado!")
        janela_pai.destroy()
        
    except ValueError:
        messagebox.showerror("Erro", "Quantidade deve ser um número inteiro e Preço deve ser um número válido.")

def excluir_produto_interface():
    """Solicita o nome e remove o produto do estoque."""
    nome_remover = simpledialog.askstring("Remover Produto", "Digite o NOME do produto a remover:")
    
    if nome_remover:
        confirmacao = messagebox.askyesno(
            "Confirmação", 
            f"Tem certeza que deseja remover '{nome_remover}' do estoque?"
        )
        if confirmacao:
            if remover_produto(nome_remover):
                messagebox.showinfo("Sucesso", f"Produto '{nome_remover}' removido.")
            else:
                messagebox.showerror("Erro", f"Produto '{nome_remover}' não encontrado.")

def buscar_produto_interface():
    """Solicita um termo e exibe os produtos correspondentes."""
    termo_busca = simpledialog.askstring("Buscar Produto", "Digite o termo de busca (nome do produto):")
    
    if termo_busca:
        termo_busca = termo_busca.lower()
        resultados = []
        for produto in estoque:
            if termo_busca in produto['nome'].lower():
                resultados.append(produto)
        
        if not resultados:
            messagebox.showinfo("Busca", f"Nenhum produto encontrado com o termo '{termo_busca}'.")
        else:
            mensagem = "**--- Resultados da Busca ---**\n\n"
            for produto in resultados:
                mensagem += f"Nome: {produto['nome']}, Qtd: {produto['quantidade']}, Preço: R${produto['preco']:.2f}\n"
            messagebox.showinfo("Resultados", mensagem)

def abrir_janela_adicionar():
    """Cria a janela com campo de Preço para adicionar produtos."""
    janela_adicionar = tk.Toplevel()
    janela_adicionar.title("Adicionar Novo Produto")
    janela_adicionar.geometry("300x250") 
    janela_adicionar.grab_set() 

    # Labels e campos de entrada
    tk.Label(janela_adicionar, text="Nome:").pack(pady=5)
    entry_nome = tk.Entry(janela_adicionar)
    entry_nome.pack(padx=10)

    tk.Label(janela_adicionar, text="Quantidade:").pack(pady=5)
    entry_quantidade = tk.Entry(janela_adicionar)
    entry_quantidade.pack(padx=10)
    
    # Campo de Preço 
    tk.Label(janela_adicionar, text="Preço (R$):").pack(pady=5)
    entry_preco = tk.Entry(janela_adicionar)
    entry_preco.pack(padx=10)

    # Botão para salvar
    botao_salvar = tk.Button(
        janela_adicionar, 
        text="Salvar Produto", 
        command=lambda: salvar_produto(entry_nome.get(), entry_quantidade.get(), entry_preco.get(), janela_adicionar)
    )
    botao_salvar.pack(pady=15)

def criar_janela_consulta_avancada():
    """Cria uma nova janela com Treeview para exibir o estoque de forma tabular e o Valor Total."""
    janela_consulta = tk.Toplevel()
    janela_consulta.title("Consulta de Estoque e Relatório")
    janela_consulta.geometry("600x400") 
    janela_consulta.grab_set() 
    
    tk.Label(janela_consulta, text="Estoque Completo", font=("Arial", 14, "bold")).pack(pady=10)

    # CONFIGURAÇÃO DO TREEVIEW (Tabela)
    frame_tabela = tk.Frame(janela_consulta)
    frame_tabela.pack(pady=10, padx=10, fill='both', expand=True)

    # Define as colunas
    colunas = ('nome', 'quantidade', 'preco')
    # O Treeview é criado dentro do frame
    tree = ttk.Treeview(frame_tabela, columns=colunas, show='headings')
    
    # Configura os cabeçalhos
    tree.heading('nome', text='NOME DO PRODUTO', anchor=tk.W)
    tree.heading('quantidade', text='QTD', anchor=tk.CENTER)
    tree.heading('preco', text='PREÇO (R$)', anchor=tk.E)
    
    # Configura a largura das colunas
    tree.column('nome', width=300, anchor=tk.W)
    tree.column('quantidade', width=80, anchor=tk.CENTER)
    tree.column('preco', width=120, anchor=tk.E)
    
    # Adiciona a barra de rolagem (Scrollbar)
    scrollbar = ttk.Scrollbar(frame_tabela, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    tree.pack(fill='both', expand=True)
    
    # Preenche o Treeview com os dados do estoque
    estoque_atual = consultar_estoque()
    
    if not estoque_atual:
        tree.insert('', tk.END, values=('O estoque está vazio.', '', ''))
    else:
        for produto in estoque_atual:
            # Insere os dados formatados
            preco_formatado = f"{produto['preco']:.2f}"
            tree.insert('', tk.END, values=(
                produto['nome'], 
                produto['quantidade'], 
                preco_formatado
            ))
    
    # Calcula e formata o valor total
    valor_total = calcular_valor_total_estoque()
    # Formatação para R$ (troca ponto por vírgula no decimal)
    valor_formatado = f"R$ {valor_total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    
    # Rótulo de rodapé para o valor total
    tk.Label(
        janela_consulta, 
        text=f"VALOR TOTAL DO ESTOQUE: {valor_formatado}", 
        font=("Arial", 12, "bold"), 
        fg="#1e88e5"
    ).pack(pady=15)


def criar_tela_principal():
    """Cria a janela principal do programa."""
    janela = tk.Tk()
    janela.title("Controle de Estoque Avançado")
    janela.geometry("400x400")
    janela.configure(bg="#f0f0f0") 

    # Título principal
    tk.Label(janela, text="SISTEMA DE ESTOQUE", font=("Arial", 16, "bold"), fg="#1e88e5", bg="#f0f0f0").pack(pady=20)
    
    # Botões de Ação
    botao_adicionar = tk.Button(janela, text="➕ Adicionar Produto", command=abrir_janela_adicionar, width=25, height=2, bg="#0f3a61", fg="white", font=("Arial", 10, "bold"))
    botao_adicionar.pack(pady=10)

    # O botão de consulta agora abre a Treeview e o Relatório
    botao_consultar = tk.Button(janela, text="🔎 Consultar Estoque & Relatório", command=criar_janela_consulta_avancada, width=25, height=2, bg="#0f3a61", fg="white", font=("Arial", 10, "bold"))
    botao_consultar.pack(pady=10)

    botao_buscar = tk.Button(janela, text="🔍 Buscar e Filtrar Produto", command=buscar_produto_interface, width=25, height=2, bg="#0f3a61", fg="white", font=("Arial", 10, "bold"))
    botao_buscar.pack(pady=10)
    
    botao_remover = tk.Button(janela, text="❌ Remover Produto", command=excluir_produto_interface, width=25, height=2, bg="#0f3a61", fg="white", font=("Arial", 10, "bold"))
    botao_remover.pack(pady=10)

    janela.mainloop()

# 3. EXECUÇÃO PRINCIPAL
if __name__ == "__main__":
    criar_tela_principal()