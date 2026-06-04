"""
Bot de preenchimento automático.

Como usar:
  1. Com o servidor rodando (python app.py), execute:
       python bot.py planilha.xlsx

  O bot abre o Chrome automaticamente, preenche todos os dados
  e fecha ao terminar. Os dados ficam salvos no banco.
"""

import sys
import time
import openpyxl
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

URL = "http://localhost:5000"
PAUSA_ENTRE_REGISTROS = 0.8


def abrir_chrome():
    opts = Options()
    opts.add_argument("--start-maximized")
    try:
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=opts)
        return driver
    except Exception as e:
        print(f"\n[ERRO] Não foi possível abrir o Chrome.")
        print(f"\n  Detalhe: {e}\n")
        sys.exit(1)


def ler_planilha(caminho):
    wb = openpyxl.load_workbook(caminho, read_only=True, data_only=True)
    ws = wb.active

    linhas = list(ws.iter_rows(values_only=True))
    if not linhas:
        print("[ERRO] Planilha vazia.")
        sys.exit(1)

    cabecalho = [str(c).strip().lower() if c else "" for c in linhas[0]]
    dados = []
    for row in linhas[1:]:
        if all(c is None for c in row):
            continue
        item = {cabecalho[i]: (str(row[i]).strip() if row[i] is not None else "") for i in range(len(cabecalho))}
        dados.append(item)

    wb.close()
    return dados


MAPEAMENTO_COLUNAS = {
    "nome":      ["nome", "name", "cliente"],
    "email":     ["email", "e-mail", "mail"],
    "telefone":  ["telefone", "tel", "fone", "celular", "phone"],
    "cpf_cnpj":  ["cpf_cnpj", "cpf", "cnpj", "documento", "doc"],
}


def normalizar(dados):
    if not dados:
        return []
    sample = list(dados[0].keys())
    mapa = {}
    for campo, aliases in MAPEAMENTO_COLUNAS.items():
        for alias in aliases:
            if alias in sample:
                mapa[campo] = alias
                break

    resultado = []
    for row in dados:
        resultado.append({campo: row.get(col, "") for campo, col in mapa.items()})
    return resultado


def preencher(driver, wait, registro, numero, total):
    driver.get(URL)

    campos = {
        "nome":     ("id", "nome"),
        "email":    ("id", "email"),
        "telefone": ("id", "telefone"),
        "cpf_cnpj": ("id", "cpf_cnpj"),
    }

    for campo, (by_tipo, locator) in campos.items():
        valor = registro.get(campo, "")
        if not valor:
            continue
        el = wait.until(EC.presence_of_element_located((By.ID, locator)))
        el.clear()
        el.send_keys(valor)

    btn = wait.until(EC.element_to_be_clickable((By.ID, "btn-salvar")))
    btn.click()

    wait.until(EC.text_to_be_present_in_element((By.ID, "toast"), "sucesso"))

    nome = registro.get("nome", "(sem nome)")
    print(f"  [{numero}/{total}] {nome} — salvo")
    time.sleep(PAUSA_ENTRE_REGISTROS)


def main():
    if len(sys.argv) < 2:
        print("Uso: python bot.py <arquivo.xlsx>")
        print("Exemplo: python bot.py clientes.xlsx")
        sys.exit(0)

    caminho = sys.argv[1]

    print(f"\nLendo planilha: {caminho}")
    dados_brutos = ler_planilha(caminho)
    dados = normalizar(dados_brutos)

    if not dados:
        print("[ERRO] Nenhum dado encontrado na planilha.")
        sys.exit(1)

    total = len(dados)
    print(f"  {total} registro(s) encontrado(s)")

    print("\nAbrindo Chrome...")
    driver = abrir_chrome()
    wait = WebDriverWait(driver, 10)

    print(f"\nIniciando preenchimento...\n")
    erros = []

    for i, reg in enumerate(dados, start=1):
        try:
            preencher(driver, wait, reg, i, total)
        except Exception as e:
            nome = reg.get("nome", f"linha {i}")
            print(f"  [{i}/{total}] ERRO em '{nome}': {e}")
            erros.append((i, nome, str(e)))

    print(f"\n{'-'*40}")
    print(f"Concluído: {total - len(erros)}/{total} registros salvos")
    if erros:
        print(f"Falhas ({len(erros)}):")
        for num, nome, motivo in erros:
            print(f"  linha {num} — {nome}: {motivo}")
    print()


if __name__ == "__main__":
    main()
