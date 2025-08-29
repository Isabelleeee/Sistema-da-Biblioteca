import tkinter as tk
from tkinter import simpledialog, messagebox

# Classes básicas
class Livro:
    def __init__(self, titulo, autor, id):
        self.titulo = titulo
        self.autor = autor
        self.id = id
        self.disponivel = True

    def __str__(self):
        return f'Titulo: {self.titulo}, Autor: {self.autor}, ID: {self.id}'

class Membro:
    def __init__(self, nome, cpf, contato):
        self.nome = nome
        self.cpf = cpf
        self.contato = contato
        self.livros_emprestados = []

    def __str__(self):
        return f'Nome: {self.nome}, CPF: {self.cpf}, Contato: {self.contato}'

# Biblioteca
class Biblioteca:
    def __init__(self):
        self.livros = []
        self.membros = []
        self.emprestimos = []

    def cadastrar_livro(self, titulo, autor, id):
        livro = Livro(titulo, autor, id)
        self.livros.append(livro)
        messagebox.showinfo("Sucesso", f"Livro cadastrado: {titulo}")

    def cadastrar_membro(self, nome, cpf, contato):
        membro = Membro(nome, cpf, contato)
        self.membros.append(membro)
        messagebox.showinfo("Sucesso", f"Membro cadastrado: {nome}")

    def registrar_emprestimo(self, titulo, cpf):
        livro = next((l for l in self.livros if l.titulo == titulo), None)
        if not livro:
            messagebox.showerror("Erro", "Livro não encontrado!")
            return
        if not livro.disponivel:
            messagebox.showerror("Erro", "Livro já emprestado!")
            return

        membro = next((m for m in self.membros if m.cpf == cpf), None)
        if not membro:
            messagebox.showerror("Erro", "Membro não encontrado!")
            return

        livro.disponivel = False
        membro.livros_emprestados.append(livro)
        self.emprestimos.append({"livro": livro.titulo, "membro": membro.nome})
        messagebox.showinfo("Sucesso", f"Empréstimo registrado: {livro.titulo} → {membro.nome}")

    def registrar_devolucao(self, titulo, cpf):
        livro = next((l for l in self.livros if l.titulo == titulo), None)
        if not livro:
            messagebox.showerror("Erro", "Livro não encontrado!")
            return

        membro = next((m for m in self.membros if m.cpf == cpf), None)
        if not membro:
            messagebox.showerror("Erro", "Membro não encontrado!")
            return

        if livro not in membro.livros_emprestados:
            messagebox.showerror("Erro", "Este membro não pegou esse livro!")
            return

        livro.disponivel = True
        membro.livros_emprestados.remove(livro)
        self.emprestimos = [e for e in self.emprestimos if not (e["livro"] == titulo and e["membro"] == membro.nome)]
        messagebox.showinfo("Sucesso", f"Livro devolvido: {titulo}")

    def listar_emprestimos(self):
        if not self.emprestimos:
            messagebox.showinfo("Empréstimos", "Nenhum empréstimo registrado!")
            return

        lista = "\n".join([f"{e['livro']} → {e['membro']}" for e in self.emprestimos])
        messagebox.showinfo("Empréstimos Ativos", lista)

# Criando biblioteca
bib = Biblioteca()

# Interface Tkinter
root = tk.Tk()
root.title("Sistema da Biblioteca")
root.geometry("300x300")

# Funções dos botões
def cadastrar_livro():
    titulo = simpledialog.askstring("Livro", "Título do livro:")
    autor = simpledialog.askstring("Livro", "Autor do livro:")
    id = simpledialog.askstring("Livro", "ID do livro:")
    if titulo and autor and id:
        bib.cadastrar_livro(titulo, autor, id)

def cadastrar_membro():
    nome = simpledialog.askstring("Membro", "Nome do membro:")
    cpf = simpledialog.askstring("Membro", "CPF do membro:")
    contato = simpledialog.askstring("Membro", "Contato do membro:")
    if nome and cpf and contato:
        bib.cadastrar_membro(nome, cpf, contato)

def emprestimo():
    titulo = simpledialog.askstring("Empréstimo", "Título do livro:")
    cpf = simpledialog.askstring("Empréstimo", "CPF do membro:")
    if titulo and cpf:
        bib.registrar_emprestimo(titulo, cpf)

def devolucao():
    titulo = simpledialog.askstring("Devolução", "Título do livro:")
    cpf = simpledialog.askstring("Devolução", "CPF do membro:")
    if titulo and cpf:
        bib.registrar_devolucao(titulo, cpf)

def listar_emprestimos():
    bib.listar_emprestimos()

# Botões da interface
btn_livro = tk.Button(root, text="Cadastrar Livro", command=cadastrar_livro)
btn_livro.pack(pady=10)

btn_membro = tk.Button(root, text="Cadastrar Membro", command=cadastrar_membro)
btn_membro.pack(pady=10)

btn_emprestimo = tk.Button(root, text="Empréstimo", command=emprestimo)
btn_emprestimo.pack(pady=10)

btn_devolucao = tk.Button(root, text="Devolução", command=devolucao)
btn_devolucao.pack(pady=10)

btn_listar = tk.Button(root, text="Listar Empréstimos", command=listar_emprestimos)
btn_listar.pack(pady=10)

root.mainloop()
