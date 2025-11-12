import customtkinter as ctk
import sqlite3

class AppFunctions:
    def __init__(self):
        self.log = None
        self.cad = None
        self.entry_user = None
        self.entry_senha = None
        self.entry_usuario = None
        self.entry_password = None
        self.logmsg_label = None
        self.cadmsg_label = None

    def create(self):
        conn = sqlite3.connect('projeto_site1.db')
        cur = conn.cursor()
        cur.execute('CREATE TABLE IF NOT EXISTS users ( id INTEGER PRIMARY KEY AUTOINCREMENT, user TEXT NOT NULL UNIQUE,' \
        'senha TEXT NOT NULL )')
        conn.commit()
        conn.close()

    def loginDB(self):
        usuario = self.entry_user.get()
        senha = self.entry_senha.get()

        conn = sqlite3.connect('projeto_site1.db')
        cur = conn.cursor()
        cur.execute('SELECT * FROM users WHERE user=? AND senha=?', (usuario, senha))
        resultado = cur.fetchone()
        conn.close()

        if resultado:
            self.logmsg_label.configure(text = "Sucesso:" + ' ' + f"Bem-vindo(a), {usuario}!", text_color='green')
        else:
            self.logmsg_label.configure(text = "Erro:" + ' ' + "Usuário ou senha incorretos!", text_color='red')

    def cadastroDB(self):
        usuario = self.entry_usuario.get()
        senha = self.entry_password.get()
        
        if usuario == '' or senha == '':
            self.cadmsg_label.configure(text = 'Preencha todos os campos!')
            return
        
        try:
            conn = sqlite3.connect('projeto_site1.db')
            cur = conn.cursor()
            cur.execute('INSERT INTO users (user, senha) VALUES (?,?)', (usuario, senha))
            conn.commit()
            conn.close()
            self.cadmsg_label.configure(text=f'Usuário {usuario} cadastrado com sucesso!', text_color='green')
            self.login()

        except sqlite3.IntegrityError:
            msg = self.cadmsg_label.configure(text=f'Erro: Usuário {usuario} já existe!', text_color='red')
           
    def cadastro(self):
        if self.log:
            self.log.destroy()

        ctk.set_appearance_mode('dark')
        self.cad = ctk.CTk()
        self.cad.resizable(False, False)
        self.cad.title('Sistema de cadastro')
        
        largura_tela = self.cad.winfo_screenwidth()
        altura_tela = self.cad.winfo_screenheight()
        largura_janela = 450
        altura_janela = 450
        pos_x = (largura_tela // 2) - (115)
        pos_y = (altura_tela // 2) - (225)
        self.cad.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")

        label_usuario = ctk.CTkLabel(self.cad, text='Usuário', font=('Comic Sans', 25, 'bold'))
        label_usuario.pack(pady = '30')

        self.entry_usuario = ctk.CTkEntry(self.cad, placeholder_text='Cadastre um Usuário', width=300, height=30)
        self.entry_usuario.pack(pady = '0')

        label_password = ctk.CTkLabel(self.cad, text='Senha', font=('Comic Sans', 25, 'bold'))
        label_password.pack(pady = '30')

        self.entry_password = ctk.CTkEntry(self.cad, placeholder_text='Cadastre uma Senha', show='*', width=300, height=30)
        self.entry_password.pack(pady='0')

        botao_cad = ctk.CTkButton(self.cad, text='Cadastrar', command=self.cadastroDB, width=300, height=30)
        botao_cad.pack(pady = '15')

        botao_irlog = ctk.CTkButton(self.cad, text='Já sou cadastrado(a)', command=self.login, width=300, height=30)
        botao_irlog.pack(pady='0')
        
        self.cadmsg_label = ctk.CTkLabel(self.cad, text='', text_color='white', font=('Comic Sans', 20, 'bold'))
        self.cadmsg_label.pack(pady='45')

        self.cad.mainloop()

    def login(self):
        if self.cad:
            self.cad.destroy()

        ctk.set_appearance_mode('dark')
        self.log = ctk.CTk()
        self.log.resizable(False, False)
        self.log.title('Sistema de login')
        
        largura_tela = self.log.winfo_screenwidth()
        altura_tela = self.log.winfo_screenheight()
        largura_janela = 450
        altura_janela = 450
        pos_x = (largura_tela // 2) - (115)
        pos_y = (altura_tela // 2) - (225)
        self.log.geometry(f'{largura_janela}x{altura_janela}+{pos_x}+{pos_y}')

        label_user = ctk.CTkLabel(self.log, text='Usuário', font=('Comic Sans', 25, 'bold'))
        label_user.pack(pady = '30')

        self.entry_user = ctk.CTkEntry(self.log, placeholder_text='Digite seu usuário', width=300, height=30)
        self.entry_user.pack(pady = '0')

        label_senha = ctk.CTkLabel(self.log, text='Senha', font=('Comic Sans', 25, 'bold'))
        label_senha.pack(pady = '30')

        self.entry_senha = ctk.CTkEntry(self.log, placeholder_text='Digite sua senha', show='*', width=300, height=30)
        self.entry_senha.pack(pady= '0')

        botao_login = ctk.CTkButton(self.log, text='Login', command=self.loginDB, width=300, height=30)
        botao_login.pack(pady='15')

        botao_ircad = ctk.CTkButton(self.log, text='Realizar cadastro', command=self.cadastro, width=300, height=30)
        botao_ircad.pack(pady='0')

        self.logmsg_label = ctk.CTkLabel(self.log, text='', text_color='white', font=('Comic Sans', 20, 'bold'))
        self.logmsg_label.pack(pady='45')

        self.log.mainloop()