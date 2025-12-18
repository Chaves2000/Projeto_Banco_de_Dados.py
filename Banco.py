# IMPORTANDO MODULO DO SQLITE
import sqlite3

class Banco():

    def __init__(self):
        self.conexão = sqlite3,connect('banco.db')
        self.createtable()

    def createTable(self):
        c = self.conexao.cursor()

        c.execute("""create table id not exist usuarios (
                idusuarios integer primary key autoincrement ,
                nome text,
                telefone text,
                email text,
                usuario text,
                senha text)""")
        self.conexao.commit()
        c.close()
        
