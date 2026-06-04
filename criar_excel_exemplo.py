"""
Gera um arquivo 'clientes_exemplo.xlsx' com dados de teste.
Execute uma vez para ter um modelo pronto para preencher com seus dados reais.
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Clientes"

cabecalho = ["nome", "email", "telefone", "cpf_cnpj"]
ws.append(cabecalho)

for cell in ws[1]:
    cell.font      = Font(bold=True, color="FFFFFF")
    cell.fill      = PatternFill("solid", fgColor="2563EB")
    cell.alignment = Alignment(horizontal="center")

ws.column_dimensions["A"].width = 28
ws.column_dimensions["B"].width = 32
ws.column_dimensions["C"].width = 20
ws.column_dimensions["D"].width = 22

exemplos = [
    ["Maria Silva",       "maria@email.com",  "(11) 91234-5678", "123.456.789-00"],
    ["João Pereira",      "joao@email.com",   "(21) 99876-5432", "987.654.321-00"],
    ["Ana Souza",         "ana@email.com",    "(31) 98765-4321", "11.222.333/0001-44"],
    ["Carlos Oliveira",   "carlos@email.com", "(41) 97654-3210", "444.555.666-77"],
    ["Fernanda Costa",    "",                 "(51) 96543-2109", ""],
]
for linha in exemplos:
    ws.append(linha)

nome_arquivo = "clientes_exemplo.xlsx"
wb.save(nome_arquivo)
print(f"Arquivo '{nome_arquivo}' criado com sucesso!")
print("Abra-o, preencha com seus dados reais e use: python bot.py clientes_exemplo.xlsx")
