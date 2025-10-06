import customtkinter as ctk
from tkinter import *
import sqlite3
from tkinter import messagebox

class BackEnd():
    #criando o banco de dados e conectando ele
    def conecta_db(self):
        self.conn = sqlite3.connect("Dados.db")
        self.cursor = self.conn.cursor()
        print("Banco de dados conectado")

    #desconectando o banco de dados
    def desconecta_db(self):
        self.conn.close()
        print("Banco de dados desconectado")

    #criar a tabela para os dados
    def criar_tabela(self):
        self.conecta_db()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Usuarios(
                Id INTEGER PRIMARY KEY AUTOINCREMENT,
                Username TEXT NOT NULL,
                Email TEXT NOT NULL,
                Password TEXT NOT NULL,
                Confirma_Password TEXT NOT NULL
            );
        """)
        self.conn.commit()
        print("Tabela criada com sucesso")
        self.desconecta_db()

    #Pegar os dados das variaveis
    def cadastrar_usuario(self):
        self.username_cadastro = self.username_cadastro_entry.get()
        self.email_cadastro = self.email_cadastro_entry.get()
        self.password_cadastro = self.password_cadastro_entry.get()
        self.confirma_password_cadastro = self.password_confirma_entry.get()

        self.conecta_db()

        self.cursor.execute("""
            INSERT INTO Usuarios (Username, Email, Password, Confirma_Password)
            VALUES(?, ?, ?, ?)""",(self.username_cadastro, self.email_cadastro, self.password_cadastro, self.confirma_password_cadastro))

        try:
            if (self.username_cadastro == "" or self.email_cadastro == "" or self.password_cadastro == "" or self.confirma_password_cadastro == ""):
                messagebox.showerror(title="Sistema de login", message="ERROR!!!\nPor favor preencha todos os campos!")
            elif(len(self.username_cadastro) < 4):
                messagebox.showwarning(title="Sistema de Login",message="O nome de usuario deve ser maior que 4 caracteres.")
            elif(len(self.password_cadastro) < 4):
                messagebox.showwarning(title="Sistema de Login",message="O Password deve ser maior que 4 caracteres.")
            elif(self.password_cadastro != self.confirma_password_cadastro):
                messagebox.showerror(title="Sistema de login",message="ERRO!!!!\nOs Password não são iguais.")
            else:
                self.conn.commit()
                messagebox.showinfo(title="Sistema de login", message=f"Cadastro feito com sucesso\nBem vindo {self.username_cadastro}")
                self.desconecta_db()
                self.limpa_entry_cadastro()
        except:
            messagebox.showerror(title="Sistema de login", message="Erro no processamento do seu cadastro!\nPor favor tente novamente")
            self.desconecta_db()

    def verifica_login(self):
        self.username_login = self.username_login_entry.get()
        self.password_login = self.password_login_entry.get()
        
        self.conecta_db()

        self.cursor.execute("""SELECT * FROM usuarios WHERE (Username =? AND Password =?)""",(self.username_login, self.password_login))

        self.verifica_dados = self.cursor.fetchone() #percorrendo na tabela usuarios

        try:
            if(self.username_login == "" or self.password_login ==""):
                messagebox.showwarning(title="Sistema de login", message="Preencha todods os campos")
            elif(self.username_login in self.verifica_dados and self.password_login in self.verifica_dados):
                messagebox.showinfo(title="Sistema de login",message=f"Parabens {self.username_login}\nlogin feito com sucesso!")
                self.desconecta_db()
                self.limpa_entry_login()
        except:
            messagebox.showerror(title="Sistema de login",message="Erro ao logar\nDados não encontrados no sistema, \nverifique o login e Password")
            self.desconecta_db()

class App(ctk.CTk, BackEnd):
    def __init__(self):
        super().__init__()
        self.configuracoes_da_janela_inicial()
        self.tela_de_login()
        self.criar_tabela()

    #Confugurando a janela principal
    def configuracoes_da_janela_inicial(self):
        self.geometry("700x400")
        self.title("Sistema de Login")
        self.resizable(False, False)


    def tela_de_login(self):
        #Trabalhando com as imagens
        self.img = PhotoImage(file="Login-PNG.png")
        self.img = self.img.subsample(3,3) #mudar as dimensões da imagem.
        self.lb_img = ctk.CTkLabel(self, text=None, image=self.img)
        self.lb_img.grid(row=1, column=0, padx=10)

        #Titulo da nossa Plataforma
        self.title = ctk.CTkLabel(self, text="Faca o seu login ou Cadastre-se\nna nossa plataforma", font=("Century Gothic", 14,"bold"))
        self.title.grid(row=0, column=0, pady=10,)

        #Criar a frame do formulario de login
        self.frame_login = ctk.CTkFrame(self, width=350, height=380)
        self.frame_login.place(x=350, y=10)

        #Colocando widgets dentro do frame - formulario de login
        self.lb_title = ctk.CTkLabel(self.frame_login, text="Faca o seu Login", font=("Century Gothic", 22,"bold"))
        self.lb_title.grid(row=0, column=0, padx=10, pady=10)

        self.username_login_entry = ctk.CTkEntry(self.frame_login, width=300, placeholder_text="Seu nome de usuario", font=("Century Gothic", 16,"bold"), corner_radius=15)
        self.username_login_entry.grid(row=1, column=0, padx=10, pady=10)

        self.password_login_entry = ctk.CTkEntry(self.frame_login, width=300, placeholder_text="Seu Password", font=("Century Gothic", 16,"bold"),corner_radius=15, show="*")
        self.password_login_entry.grid(row=2, column=0, padx=10, pady=10)

        self.ver_password = ctk.CTkCheckBox(self.frame_login, text="Clique para ver o Password" ,font=("Century Gothic", 12,"bold"), corner_radius=20)
        self.ver_password.grid(row=3, column=0, padx=10, pady=10)

        self.button_login = ctk.CTkButton(self.frame_login, width=300, text="Fazer Login", font=("Century Gothic", 16,"bold"), corner_radius=15, command=self.verifica_login)
        self.button_login.grid(row=4, column=0, padx=10, pady=10)

        self.span = ctk.CTkLabel(self.frame_login, text="Se não tem conta,\nclique no botão abaixo para fazer o cadastro", font=("Century Gothic", 10))
        self.span.grid(row=5, column=0, padx=10, pady=10)

        self.button_cadastro = ctk.CTkButton(self.frame_login, width=300, fg_color="green", hover_color="#050", text="Fazer Cadastro", font=("Century Gothic", 16,"bold"), corner_radius=15, command=self.tela_cadastro)
        self.button_cadastro.grid(row=6, column=0, padx=10, pady=10)


    def tela_cadastro(self):
        #Remover o formulario de login
        self.frame_login.place_forget()

        #Criar a frame do formulario de Cadastro
        self.frame_cadastro = ctk.CTkFrame(self, width=350, height=380)
        self.frame_cadastro.place(x=350, y=10)

        #Criando nosso titulo
        self.lb_title = ctk.CTkLabel(self.frame_cadastro, text="Faca o seu Cadastro", font=("Century Gothic", 22,"bold"))
        self.lb_title.grid(row=0, column=0, padx=10, pady=10)
        
        #Criar os nossos Widgets da tela de cadastro
        self.username_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Nome de usuario", font=("Century Gothic", 16,"bold"), corner_radius=15)
        self.username_cadastro_entry.grid(row=1, column=0, padx=10, pady=5)

        self.email_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="E-mail", font=("Century Gothic", 16,"bold"), corner_radius=15)
        self.email_cadastro_entry.grid(row=2, column=0, padx=10, pady=5)

        self.password_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Password", font=("Century Gothic", 16,"bold"),corner_radius=15, show="*")
        self.password_cadastro_entry.grid(row=3, column=0, padx=10, pady=5)

        self.password_confirma_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Confirme seu Password", font=("Century Gothic", 16,"bold"),corner_radius=15, show="*")
        self.password_confirma_entry.grid(row=4, column=0, padx=10, pady=5)

        #para pegar o valor ao clicar na checkbox
        check_var = ctk.StringVar(value="off")
        def check_value():
            value = check_var.get()
            if value == "On":
                self.password_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Password", font=("Century Gothic", 16,"bold"),corner_radius=15)
                self.password_cadastro_entry.grid(row=3, column=0, padx=10, pady=5)
            else:
                self.password_cadastro_entry = ctk.CTkEntry(self.frame_cadastro, width=300, placeholder_text="Password", font=("Century Gothic", 16,"bold"),corner_radius=15,show="*")
                self.password_cadastro_entry.grid(row=3, column=0, padx=10, pady=5)

        self.ver_password = ctk.CTkCheckBox(self.frame_cadastro, text="Clique para ver o Password" ,font=("Century Gothic", 12,"bold"), corner_radius=20,
        variable=check_var, onvalue="On", offvalue="Off", command=check_value)#esta linha mostra a variavel check_var e oque printar quando marcar e desmarcar e tambem o comando q vai mostrar
        self.ver_password.grid(row=5, column=0, pady=10)

        self.button_cadastrar_user = ctk.CTkButton(self.frame_cadastro, width=300, fg_color="green", hover_color="#050", text="Fazer Cadastro", font=("Century Gothic", 16,"bold"), corner_radius=15, command=self.cadastrar_usuario)
        self.button_cadastrar_user.grid(row=6, column=0, padx=10, pady=5)

        self.button_login_back = ctk.CTkButton(self.frame_cadastro, width=300, text="Voltar ao Login", font=("Century Gothic", 16,"bold"), corner_radius=15, fg_color="#444", hover_color="#333", command=self.tela_de_login)
        self.button_login_back.grid(row=7, column=0, padx=10, pady=10)

    #Funcão para limpar os dados digitados no cadastro
    def limpa_entry_cadastro(self):
        self.username_cadastro_entry.delete(0, END)
        self.email_cadastro_entry.delete(0, END)
        self.password_cadastro_entry.delete(0, END)
        self.password_confirma_entry.delete(0, END)

    #Função para limpar os dados digitados no login
    def limpa_entry_login(self):
        self.username_login_entry.delete(0, END)
        self.password_login_entry.delete(0, END)

if __name__=="__main__":
    app = App()
    app.mainloop()