
import tkinter as tk
from tkinter import messagebox, ttk

# ==========================================
# 1. CLASSE PRINCIPAL
# ==========================================

class Animal:

    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        self.fome = 50

    def apresentar(self):
        return f"Nome: {self.nome}\nIdade: {self.idade} anos\nFome: {self.fome}%"

    def alimentar(self):
        self.fome -= 20

        if self.fome < 0:
            self.fome = 0

        return f"{self.nome} foi alimentado!"
    def emitir_som(self):
        return "O animal fez um som."


# ==========================================
# 2. HERANÇA
# ==========================================

class Cachorro(Animal):
    def emitir_som(self):
        return "Au au! O cachorro latiu!"

class Gato(Animal):
    def emitir_som(self):
        return "Miau! O gato miou!"

class Coelho(Animal):
    def emitir_som(self):
        return "O coelho fez um barulhinho!"


# ==========================================
# 3. CLASSE QUE GERENCIA OS ANIMAIS
# ==========================================

class PetShop:

    def __init__(self):
        self.animais = []

    def adicionar_animal(self, animal):
        self.animais.append(animal)

    def listar_animais(self):
        return self.animais

    def buscar_animal(self, nome):
        for animal in self.animais:
            if animal.nome.lower() == nome.lower():
                return animal

        return None


# ==========================================
# 4. INTERFACE GRÁFICA
# ==========================================

class Aplicativo:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("GOV.##")
        self.janela.geometry("650x550")
        self.janela.configure(bg="#eeeeee")

        # Criando o objeto PetShop
        self.petshop = PetShop()

        # Título 
        titulo = tk.Label(
            janela,
            text="Identifique-se no GOV.## com seu CPF",
            font=("Arial", 20, "bold"),
            bg="#eeeeee"
        )
        titulo.pack(pady=15)
        # Área de cadastro
        frame_cadastro = tk.LabelFrame(
            janela,
            text="Suas Informações",
            font=("Arial", 11, "bold"),
            bg="#eeeeee",
            padx=10,
            pady=10
        )
        frame_cadastro.pack(fill="x", padx=20)

        # Nome
        tk.Label(frame_cadastro, text="Nome:", bg="#eeeeee").grid(
            row=0, column=0, sticky="w"
        )

        self.campo_nome = tk.Entry(frame_cadastro, width=25)
        self.campo_nome.grid(row=0, column=1, padx=5, pady=5)

        # Idade
        tk.Label(frame_cadastro, text="Idade:", bg="#eeeeee").grid(
            row=1, column=0, sticky="w"
        )

        self.campo_idade = tk.Entry(frame_cadastro, width=25)
        self.campo_idade.grid(row=1, column=1, padx=5, pady=5)

        # Tipo
        tk.Label(frame_cadastro, text="CPF:", bg="#eeeeee").grid(
            row=2, column=0, sticky="w"
        )

        self.tipo_animal = tk.Entry(frame_cadastro, width=25)

        self.tipo_animal.grid(row=2, column=1, padx=5, pady=5)

        # Botão cadastrar
        botao_cadastrar = tk.Button(
            frame_cadastro,
            text="Entrar",
            command=self.cadastrar,
            bg="#4CAF50",
            fg="white"
        )
        botao_cadastrar.grid(
            row=3, column=0, columnspan=2, pady=10
        )

        # ======================================
        # LISTA DE ANIMAIS
        # ======================================

        # frame_lista = tk.LabelFrame(
        #     janela,
        #     text="Animais cadastrados",
        #     font=("Arial", 11, "bold"),
        #     bg="#eeeeee",
        #     padx=10,
        #     pady=10
        # )
        # frame_lista.pack(fill="both", expand=True, padx=20, pady=10)

        # self.lista = tk.Listbox(
        #     frame_lista,
        #     height=8,
        #     font=("Arial", 11)
        # )
        # self.lista.pack(fill="both", expand=True)

        # # Quando selecionar um animal
        # self.lista.bind(
        #     "<<ListboxSelect>>",
        #     self.mostrar_detalhes
        # )

        # ======================================
        # INFORMAÇÕES DO ANIMAL
        # ======================================

        # self.informacoes = tk.Label(
        #     janela,
        #     text="Selecione um animal para ver suas informações.",
        #     font=("Arial", 11),
        #     bg="#eeeeee",
        #     justify="left"
        # )
        # self.informacoes.pack(pady=10)

        # # Botões de ações
        # frame_acoes = tk.Frame(janela, bg="#eeeeee")
        # frame_acoes.pack(pady=10)

        # tk.Button(
        #     frame_acoes,
        #     text="Alimentar",
        #     command=self.alimentar,
        #     bg="#2196F3",
        #     fg="white",
        #     width=12
        # ).pack(side="left", padx=5)

        # tk.Button(
        #     frame_acoes,
        #     text="Emitir som",
        #     command=self.emitir_som,
        #     bg="#FF9800",
        #     fg="white",
        #     width=12
        # ).pack(side="left", padx=5)

    # ==========================================
    # 5. MÉTODOS DA INTERFACE
    # ==========================================

    def cadastrar(self):

        nome = self.campo_nome.get()
        idade = self.campo_idade.get()
        cpf = self.tipo_animal.get()

        if nome.strip() == "" or idade.strip() == "" or cpf.strip() == "":
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos!"
        )
            return

        try:
            idade = int(idade)

            if idade < 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Digite uma idade válida!"
        )
            return
        try:
            cpf = int(cpf)

            if cpf < 9999999999 or cpf > 99999999999:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Digite um CPF valido sem pontuação(ex:12345678910)"
        )
            return

        messagebox.showerror(
            "Erro",
            f"não fui possivel válidar, verifique as informações"
    )

        self.campo_nome.delete(0, tk.END)
        self.campo_idade.delete(0, tk.END)
        self.tipo_animal.delete(0, tk.END)
    
    # def atualizar_lista(self):

    #     self.lista.delete(0, tk.END)

    #     for animal in self.petshop.listar_animais():
    #         self.lista.insert(
    #             tk.END,
    #             f"{animal.nome} - {type(animal).__name__}"
    #         )
    

    #     self.atualizar_lista()

    #     self.campo_nome.delete(0, tk.END)
    #     self.campo_idade.delete(0, tk.END)
    #     self.tipo_animal.delete(0, tk.END)

    #     messagebox.showinfo(
    #         "Sucesso",
    #         f"{nome} foi cadastrado!"
    #     )


    def animal_selecionado(self):

        selecao = self.lista.curselection()

        if not selecao:
            return None

        indice = selecao[0]

        return self.petshop.listar_animais()[indice]

    def mostrar_detalhes(self, evento):

        animal = self.animal_selecionado()

        if animal is not None:
            self.informacoes.config(
                text=animal.apresentar()
            )

    def alimentar(self):

        animal = self.animal_selecionado()

        if animal is None:
            messagebox.showwarning(
                "Atenção",
                "Selecione um animal!"
            )
            return

        mensagem = animal.alimentar()

        self.informacoes.config(
            text=animal.apresentar()
        )

        messagebox.showinfo("Alimentação", mensagem)

    def emitir_som(self):

        animal = self.animal_selecionado()

        if animal is None:
            messagebox.showwarning(
                "Atenção",
                "Selecione um animal!"
            )
            return

        # Cada classe possui seu próprio comportamento
        mensagem = animal.emitir_som()

        messagebox.showinfo("Som do animal", mensagem)


# ==========================================
# 6. INICIALIZANDO O PROGRAMA
# ==========================================

janela = tk.Tk()

app = Aplicativo(janela)

janela.mainloop()