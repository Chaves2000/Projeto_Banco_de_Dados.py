from Banco import Banco

class Usuarios(object):
    def __init__(self,idusuario = 0, nome = "", telefone = "",
                email = "", usuario = "", senha = ""):
        self.info = {}
        self.idusuario = idusuario
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.usuario = usuario
        self.senha = senha

    def insertUser(self):
        banco = Banco()
        try:
            c = banco.conexao.cursor()
            c.execute("insert into usuarios (nome, telefone, email, usuarios , senha) value ('" + self.nome + "', '" + self.telefone +
                "', '" + self.email + "', '" + self.usuario + "', '" + self.senha + "' )")
            banco.conexao.commit()
            c.close()
            return "Usuario cadastrado com sucesso!"
        except:
            return "Ocarreu um erro na inserção do usuario"
                            
    def updateUser(self):
        banco = banco()
        try:
            c = banco.conexao.cursor()
            c.execute("insert into usuarios (nome, telefone, email, usuarios , senha) value ('" + self.nome + 
                "', '" + self.email + "', '" + self.usuario + "', '" + self.senha + 
                "' where idusuario = " + self.idusuario + " ")

            banco.conexao.commit()
            c.close()
            return "Usuario atualizado com sucesso!"
        except: 
            return "Ocorreu um erro na alteração do usuario"

    def deleteUser(self):
        banco = Banco()
        try:
            c = banco.conexao.cursor()
            c.execute("delete from usuarios where idusuarios = " + self.idusuario + " ")

            banco.conexao.commit()
            c.close()
            return "Usuario excluido com sucesso!"
        except:
            return "Ocorreu um erro na exclusao do usuario"

    def selectUser(self, idusuario):
        banco = banco()
        try:
            c = Banco.conexao.cursor()
            c.execute("select * from usuarios where idusuario = " + idusuario + " ")

            for linha in c:
                self.idusuario = linha[0]
                self.nome = linha[1]
                self.telefone = linha[2]
                self.email = [3]
                self.usuario = linha[4]
                self.senha = linha[5]

            c.close()
            return "Busca feita com sucesso!"
        except:
            return "Ocorreu um erro na busca do usuario"


