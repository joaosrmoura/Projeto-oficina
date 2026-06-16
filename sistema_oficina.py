from PyQt5 import uic, QtWidgets
import pymysql.connections
import os

BASE = os.path.dirname(os.path.abspath(__file__))
def ui(nome): return os.path.join(BASE, "qtdesigner", nome)

banco = pymysql.connections.Connection(
    host="localhost",
    user="root",
    passwd="",
    database="sistema_oficina"
)

app = QtWidgets.QApplication([])

login         = uic.loadUi(ui("tela_login.ui"))
inicial       = uic.loadUi(ui("tela_inicial.ui"))
clientes      = uic.loadUi(ui("tela_clientes.ui"))
carros        = uic.loadUi(ui("tela_carros.ui"))
servicos      = uic.loadUi(ui("tela_servico.ui"))
ordens        = uic.loadUi(ui("tela_os.ui"))
cad_cliente   = uic.loadUi(ui("cadastrar_cliente.ui"))
cad_carro     = uic.loadUi(ui("cadastrar_carro.ui"))
cad_servico   = uic.loadUi(ui("cadastrar_servico.ui"))
cad_os        = uic.loadUi(ui("cadastrar_os.ui"))
att_cliente   = uic.loadUi(ui("atualizar_cliente.ui"))
att_carro     = uic.loadUi(ui("atualizar_carro.ui"))
att_servico   = uic.loadUi(ui("atualizar_servico.ui"))
att_os        = uic.loadUi(ui("atualizar_os.ui"))

# ── LOGIN ──────────────────────────────────────────────
def fazer_login():
    if login.txt_usuario.text() == "admin" and login.txt_senha.text() == "admin":
        login.hide()
        inicial.show()
    else:
        QtWidgets.QMessageBox.warning(None, "Erro", "Usuário ou senha incorretos!")

# ── CLIENTES ───────────────────────────────────────────
def listar_clientes():
    clientes.show()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM clientes")
    dados = cursor.fetchall()
    clientes.tableWidget_cliente.setRowCount(len(dados))
    clientes.tableWidget_cliente.setColumnCount(5)
    for i, linha in enumerate(dados):
        for j, valor in enumerate(linha):
            clientes.tableWidget_cliente.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def cadastrar_cliente():
    cursor = banco.cursor()
    cursor.execute("INSERT INTO clientes(nome,cpf,telefone,email) VALUES (%s,%s,%s,%s)", (
        cad_cliente.lineEdit.text(),
        cad_cliente.lineEdit_2.text(),
        cad_cliente.lineEdit_3.text(),
        cad_cliente.lineEdit_4.text()
    ))
    banco.commit()
    cad_cliente.lineEdit.setText("")
    cad_cliente.lineEdit_2.setText("")
    cad_cliente.lineEdit_3.setText("")
    cad_cliente.lineEdit_4.setText("")
    cad_cliente.hide()
    listar_clientes()

def abrir_att_cliente():
    linha = clientes.tableWidget_cliente.currentRow()
    att_cliente.setProperty("id", clientes.tableWidget_cliente.item(linha, 0).text())
    att_cliente.lineEdit.setText(clientes.tableWidget_cliente.item(linha, 1).text())
    att_cliente.lineEdit_2.setText(clientes.tableWidget_cliente.item(linha, 2).text())
    att_cliente.lineEdit_3.setText(clientes.tableWidget_cliente.item(linha, 3).text() or "")
    att_cliente.lineEdit_4.setText(clientes.tableWidget_cliente.item(linha, 4).text() or "")
    att_cliente.show()

def atualizar_cliente():
    cursor = banco.cursor()
    cursor.execute("UPDATE clientes SET nome=%s,cpf=%s,telefone=%s,email=%s WHERE id_cliente=%s", (
        att_cliente.lineEdit.text(),
        att_cliente.lineEdit_2.text(),
        att_cliente.lineEdit_3.text(),
        att_cliente.lineEdit_4.text(),
        att_cliente.property("id")
    ))
    banco.commit()
    att_cliente.hide()
    listar_clientes()

def deletar_cliente():
    linha = clientes.tableWidget_cliente.currentRow()
    id_ = clientes.tableWidget_cliente.item(linha, 0).text()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM clientes WHERE id_cliente=%s", (id_,))
    banco.commit()
    listar_clientes()

# ── CARROS ─────────────────────────────────────────────
def listar_carros():
    carros.show()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM carros")
    dados = cursor.fetchall()
    carros.tableWidget_carros.setRowCount(len(dados))
    carros.tableWidget_carros.setColumnCount(7)
    for i, linha in enumerate(dados):
        for j, valor in enumerate(linha):
            carros.tableWidget_carros.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def cadastrar_carro():
    cursor = banco.cursor()
    cursor.execute("INSERT INTO carros(id_cliente,placa,marca,modelo,ano,cor) VALUES (%s,%s,%s,%s,%s,%s)", (
        cad_carro.lineEdit.text(),
        cad_carro.lineEdit_2.text(),
        cad_carro.lineEdit_3.text(),
        cad_carro.lineEdit_4.text(),
        cad_carro.lineEdit_5.text(),
        cad_carro.lineEdit_6.text()
    ))
    banco.commit()
    cad_carro.lineEdit.setText("")
    cad_carro.lineEdit_2.setText("")
    cad_carro.lineEdit_3.setText("")
    cad_carro.lineEdit_4.setText("")
    cad_carro.lineEdit_5.setText("")
    cad_carro.lineEdit_6.setText("")
    cad_carro.hide()
    listar_carros()

def abrir_att_carro():
    linha = carros.tableWidget_carros.currentRow()
    att_carro.setProperty("id", carros.tableWidget_carros.item(linha, 0).text())
    att_carro.lineEdit.setText(carros.tableWidget_carros.item(linha, 1).text())
    att_carro.lineEdit_2.setText(carros.tableWidget_carros.item(linha, 2).text())
    att_carro.lineEdit_3.setText(carros.tableWidget_carros.item(linha, 3).text() or "")
    att_carro.lineEdit_4.setText(carros.tableWidget_carros.item(linha, 4).text() or "")
    att_carro.lineEdit_5.setText(carros.tableWidget_carros.item(linha, 5).text() or "")
    att_carro.lineEdit_6.setText(carros.tableWidget_carros.item(linha, 6).text() or "")
    att_carro.show()

def atualizar_carro():
    cursor = banco.cursor()
    cursor.execute("UPDATE carros SET id_cliente=%s,placa=%s,marca=%s,modelo=%s,ano=%s,cor=%s WHERE id_carro=%s", (
        att_carro.lineEdit.text(),
        att_carro.lineEdit_2.text(),
        att_carro.lineEdit_3.text(),
        att_carro.lineEdit_4.text(),
        att_carro.lineEdit_5.text(),
        att_carro.lineEdit_6.text(),
        att_carro.property("id")
    ))
    banco.commit()
    att_carro.hide()
    listar_carros()

def deletar_carro():
    linha = carros.tableWidget_carros.currentRow()
    id_ = carros.tableWidget_carros.item(linha, 0).text()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM carros WHERE id_carro=%s", (id_,))
    banco.commit()
    listar_carros()

# ── SERVIÇOS ───────────────────────────────────────────
def listar_servicos():
    servicos.show()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM servicos")
    dados = cursor.fetchall()
    servicos.tableWidget_servico.setRowCount(len(dados))
    servicos.tableWidget_servico.setColumnCount(4)
    for i, linha in enumerate(dados):
        for j, valor in enumerate(linha):
            servicos.tableWidget_servico.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def cadastrar_servico():
    cursor = banco.cursor()
    cursor.execute("INSERT INTO servicos(nome,descricao,valor) VALUES (%s,%s,%s)", (
        cad_servico.lineEdit.text(),
        cad_servico.lineEdit_2.text(),
        cad_servico.lineEdit_3.text()
    ))
    banco.commit()
    cad_servico.lineEdit.setText("")
    cad_servico.lineEdit_2.setText("")
    cad_servico.lineEdit_3.setText("")
    cad_servico.hide()
    listar_servicos()

def abrir_att_servico():
    linha = servicos.tableWidget_servico.currentRow()
    att_servico.setProperty("id", servicos.tableWidget_servico.item(linha, 0).text())
    att_servico.lineEdit.setText(servicos.tableWidget_servico.item(linha, 1).text())
    att_servico.lineEdit_2.setText(servicos.tableWidget_servico.item(linha, 2).text())
    att_servico.lineEdit_3.setText(servicos.tableWidget_servico.item(linha, 3).text())
    att_servico.show()

def atualizar_servico():
    cursor = banco.cursor()
    cursor.execute("UPDATE servicos SET nome=%s,descricao=%s,valor=%s WHERE id_servico=%s", (
        att_servico.lineEdit.text(),
        att_servico.lineEdit_2.text(),
        att_servico.lineEdit_3.text(),
        att_servico.property("id")
    ))
    banco.commit()
    att_servico.hide()
    listar_servicos()

def deletar_servico():
    linha = servicos.tableWidget_servico.currentRow()
    id_ = servicos.tableWidget_servico.item(linha, 0).text()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM servicos WHERE id_servico=%s", (id_,))
    banco.commit()
    listar_servicos()

# ── ORDENS DE SERVIÇO ──────────────────────────────────
def listar_os():
    ordens.show()
    cursor = banco.cursor()
    cursor.execute("SELECT * FROM ordem_servico")
    dados = cursor.fetchall()
    ordens.tableWidget_os.setRowCount(len(dados))
    ordens.tableWidget_os.setColumnCount(9)
    for i, linha in enumerate(dados):
        for j, valor in enumerate(linha):
            ordens.tableWidget_os.setItem(i, j, QtWidgets.QTableWidgetItem(str(valor)))

def cadastrar_os():
    cursor = banco.cursor()
    cursor.execute("INSERT INTO ordem_servico(id_cliente,id_carro,id_servico,data_entrada,data_saida,status_os,observacoes,valor_total) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)", (
        cad_os.lineEdit.text(),
        cad_os.lineEdit_2.text(),
        cad_os.lineEdit_3.text(),
        cad_os.lineEdit_5.text(),
        cad_os.lineEdit_6.text() or None,
        cad_os.lineEdit_4.text() or "Aberta",
        cad_os.lineEdit_8.text(),
        cad_os.lineEdit_9.text() or None
    ))
    banco.commit()
    cad_os.lineEdit.setText("")
    cad_os.lineEdit_2.setText("")
    cad_os.lineEdit_3.setText("")
    cad_os.lineEdit_4.setText("")
    cad_os.lineEdit_5.setText("")
    cad_os.lineEdit_6.setText("")
    cad_os.lineEdit_8.setText("")
    cad_os.lineEdit_9.setText("")
    cad_os.hide()
    listar_os()

def abrir_att_os():
    linha = ordens.tableWidget_os.currentRow()
    att_os.setProperty("id", ordens.tableWidget_os.item(linha, 0).text())
    att_os.lineEdit.setText(ordens.tableWidget_os.item(linha, 1).text())
    att_os.lineEdit_2.setText(ordens.tableWidget_os.item(linha, 2).text())
    att_os.lineEdit_3.setText(ordens.tableWidget_os.item(linha, 3).text())
    att_os.lineEdit_5.setText(ordens.tableWidget_os.item(linha, 4).text())
    att_os.lineEdit_6.setText(ordens.tableWidget_os.item(linha, 5).text() or "")
    att_os.lineEdit_4.setText(ordens.tableWidget_os.item(linha, 6).text() or "")
    att_os.lineEdit_8.setText(ordens.tableWidget_os.item(linha, 7).text() or "")
    att_os.lineEdit_9.setText(ordens.tableWidget_os.item(linha, 8).text() or "")
    att_os.show()

def atualizar_os():
    cursor = banco.cursor()
    cursor.execute("UPDATE ordem_servico SET id_cliente=%s,id_carro=%s,id_servico=%s,data_entrada=%s,data_saida=%s,status_os=%s,observacoes=%s,valor_total=%s WHERE id_os=%s", (
        att_os.lineEdit.text(),
        att_os.lineEdit_2.text(),
        att_os.lineEdit_3.text(),
        att_os.lineEdit_5.text(),
        att_os.lineEdit_6.text() or None,
        att_os.lineEdit_4.text(),
        att_os.lineEdit_8.text(),
        att_os.lineEdit_9.text() or None,
        att_os.property("id")
    ))
    banco.commit()
    att_os.hide()
    listar_os()

def deletar_os():
    linha = ordens.tableWidget_os.currentRow()
    id_ = ordens.tableWidget_os.item(linha, 0).text()
    cursor = banco.cursor()
    cursor.execute("DELETE FROM ordem_servico WHERE id_os=%s", (id_,))
    banco.commit()
    listar_os()

# ── CONEXÕES DOS BOTÕES ────────────────────────────────
login.btn_login.clicked.connect(fazer_login)

inicial.btn_cliente.clicked.connect(listar_clientes)
inicial.btn_carros.clicked.connect(listar_carros)
inicial.btn_servico.clicked.connect(listar_servicos)
inicial.btn_os.clicked.connect(listar_os)

clientes.cad_cliente.clicked.connect(cad_cliente.show)
clientes.att_cliente.clicked.connect(abrir_att_cliente)
clientes.del_cliente.clicked.connect(deletar_cliente)
cad_cliente.cadastrar_cliente.clicked.connect(cadastrar_cliente)
att_cliente.atualizar_cliente.clicked.connect(atualizar_cliente)

carros.cad_carros.clicked.connect(cad_carro.show)
carros.att_carros.clicked.connect(abrir_att_carro)
carros.del_carros.clicked.connect(deletar_carro)
cad_carro.cadastrar_carro.clicked.connect(cadastrar_carro)
att_carro.atualizar_carro.clicked.connect(atualizar_carro)

servicos.cad_servico.clicked.connect(cad_servico.show)
servicos.att_servico.clicked.connect(abrir_att_servico)
servicos.del_servico.clicked.connect(deletar_servico)
cad_servico.cadastrar_servico.clicked.connect(cadastrar_servico)
att_servico.atualizar_servico.clicked.connect(atualizar_servico)

ordens.cad_os.clicked.connect(cad_os.show)
ordens.att_os.clicked.connect(abrir_att_os)
ordens.del_os.clicked.connect(deletar_os)
cad_os.cadastrar_os.clicked.connect(cadastrar_os)
att_os.atualizar_os.clicked.connect(atualizar_os)

login.show()
app.exec()
