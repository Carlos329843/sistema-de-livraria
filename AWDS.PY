import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Dict, Any

class BookstoreSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Livraria")
        self.root.geometry("800x600")
        
        # Lista para armazenar os livros
        self.books: List[Dict[str, Any]] = []
        
        # Criar a interface
        self.create_widgets()
        
    def create_widgets(self):
        """Cria todos os widgets da interface"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Frame de entrada de dados
        input_frame = ttk.LabelFrame(main_frame, text="Adicionar Novo Livro", padding="10")
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos de entrada - Título
        ttk.Label(input_frame, text="Título:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.title_entry = ttk.Entry(input_frame, width=30)
        self.title_entry.grid(row=0, column=1, sticky=tk.W)
        
        # Campos de entrada - Autor
        ttk.Label(input_frame, text="Autor:").grid(row=1, column=0, sticky=tk.W, padx=(0, 5))
        self.author_entry = ttk.Entry(input_frame, width=30)
        self.author_entry.grid(row=1, column=1, sticky=tk.W)
        
        # Campos de entrada - Ano
        ttk.Label(input_frame, text="Ano:").grid(row=2, column=0, sticky=tk.W, padx=(0, 5))
        self.year_entry = ttk.Entry(input_frame, width=30)
        self.year_entry.grid(row=2, column=1, sticky=tk.W)
        
        # Botão Adicionar Livro
        self.add_button = ttk.Button(input_frame, text="Adicionar Livro", command=self.add_book)
        self.add_button.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Frame de pesquisa
        search_frame = ttk.LabelFrame(main_frame, text="Pesquisar Livros", padding="10")
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(search_frame, text="Pesquisar:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.search_entry = ttk.Entry(search_frame, width=30)
        self.search_entry.grid(row=0, column=1, sticky=tk.W)
        
        self.search_button = ttk.Button(search_frame, text="Pesquisar", command=self.search_books)
        self.search_button.grid(row=0, column=2, padx=(10, 0))
        
        # Botão para limpar pesquisa
        self.clear_search_button = ttk.Button(search_frame, text="Mostrar Todos", command=self.show_all_books)
        self.clear_search_button.grid(row=0, column=3, padx=(10, 0))
        
        # Frame de controles
        controls_frame = ttk.Frame(main_frame)
        controls_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Botões de ordenação
        ttk.Button(controls_frame, text="Ordenar por Título", 
                  command=lambda: self.sort_books('title')).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(controls_frame, text="Ordenar por Autor", 
                  command=lambda: self.sort_books('author')).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(controls_frame, text="Ordenar por Ano", 
                  command=lambda: self.sort_books('year')).pack(side=tk.LEFT, padx=(0, 10))
        
        # Botão Remover
        self.remove_button = ttk.Button(controls_frame, text="Remover Livro Selecionado", 
                                       command=self.remove_book)
        self.remove_button.pack(side=tk.RIGHT)
        
        # Treeview para exibir os livros
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Criar a treeview com scrollbar
        self.tree = ttk.Treeview(tree_frame, columns=('Título', 'Autor', 'Ano'), show='headings')
        
        # Definir headings
        self.tree.heading('Título', text='Título')
        self.tree.heading('Autor', text='Autor')
        self.tree.heading('Ano', text='Ano')
        
        # Definir largura das colunas
        self.tree.column('Título', width=300)
        self.tree.column('Autor', width=250)
        self.tree.column('Ano', width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Bind duplo clique para edição rápida
        self.tree.bind('<Double-1>', self.on_double_click)
        
        # Bind Enter key para adicionar livro
        self.root.bind('<Return>', lambda event: self.add_book())
        
    def add_book(self):
        """Adiciona um livro à lista"""
        title = self.title_entry.get().strip()
        author = self.author_entry.get().strip()
        year = self.year_entry.get().strip()
        
        # Validação básica
        if not title or not author or not year:
            messagebox.showerror("Erro", "Por favor, preencha todos os campos.")
            return
        
        # Validar ano
        try:
            year_int = int(year)
            if year_int < 0 or year_int > 2024:  # Ano atual como limite máximo
                messagebox.showerror("Erro", "Por favor, insira um ano válido.")
                return
        except ValueError:
            messagebox.showerror("Erro", "Por favor, insira um ano válido.")
            return
        
        # Adicionar livro à lista
        book = {
            'title': title,
            'author': author,
            'year': year_int
        }
        self.books.append(book)
        
        # Atualizar treeview
        self.update_treeview()
        
        # Limpar campos de entrada
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)
        
        # Focar no campo título
        self.title_entry.focus()
        
    def search_books(self):
        """Pesquisa livros usando busca linear"""
        search_term = self.search_entry.get().strip().lower()
        
        if not search_term:
            self.show_all_books()
            return
        
        # Busca linear nos livros
        results = []
        for book in self.books:
            if (search_term in book['title'].lower() or 
                search_term in book['author'].lower() or
                search_term in str(book['year'])):
                results.append(book)
        
        # Atualizar treeview com resultados
        self.update_treeview(results)
        
    def show_all_books(self):
        """Mostra todos os livros"""
        self.search_entry.delete(0, tk.END)
        self.update_treeview()
        
    def sort_books(self, key: str):
        """Ordena os livros por título, autor ou ano"""
        if key == 'year':
            self.books.sort(key=lambda x: x[key])
        else:
            self.books.sort(key=lambda x: x[key].lower())
        
        self.update_treeview()
        
    def remove_book(self):
        """Remove o livro selecionado"""
        selected_item = self.tree.selection()
        
        if not selected_item:
            messagebox.showwarning("Aviso", "Por favor, selecione um livro para remover.")
            return
        
        # Confirmar remoção
        item = self.tree.item(selected_item[0])
        book_title = item['values'][0]
        
        if messagebox.askyesno("Confirmar", f"Tem certeza que deseja remover o livro '{book_title}'?"):
            # Encontrar índice do livro
            index = -1
            for i, book in enumerate(self.books):
                if (book['title'] == item['values'][0] and 
                    book['author'] == item['values'][1] and 
                    book['year'] == int(item['values'][2])):
                    index = i
                    break
            
            if index != -1:
                # Remover da lista
                self.books.pop(index)
                
                # Remover da treeview
                self.tree.delete(selected_item[0])
                
    def on_double_click(self, event):
        """Edita o livro selecionado com duplo clique"""
        selected_item = self.tree.selection()
        if selected_item:
            item = self.tree.item(selected_item[0])
            values = item['values']
            
            # Preencher campos de entrada com dados do livro selecionado
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, values[0])
            
            self.author_entry.delete(0, tk.END)
            self.author_entry.insert(0, values[1])
            
            self.year_entry.delete(0, tk.END)
            self.year_entry.insert(0, values[2])
            
            # Remover o livro antigo
            self.remove_book()
            
    def update_treeview(self, books_list=None):
        """Atualiza a treeview com a lista de livros"""
        # Limpar treeview
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Usar lista fornecida ou lista completa
        display_books = books_list if books_list is not None else self.books
        
        # Adicionar livros à treeview
        for book in display_books:
            self.tree.insert('', tk.END, values=(book['title'], book['author'], book['year']))
    
    def run(self):
        """Executa a aplicação"""
        self.root.mainloop()

# Criar e executar a aplicação
if __name__ == "__main__":
    app = BookstoreSystem()
    app.run()