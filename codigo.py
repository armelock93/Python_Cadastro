



# Passo 5: Repetir o passo 4 até acabar a lista de produtos

import pyautogui
import time
import pandas

pyautogui.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1: Entrar no sistema da empresa

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")


# Passo 2: Fazer login

pyautogui.write(link)
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(3)
pyautogui.click(x=377, y=462)
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("1234567")
pyautogui.press("tab")
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(3)


# Passo 3: Abrir a base de dados
#instalar pandas e openpyxl

tabela = pandas.read_csv("produtos.csv")
#print(tabela)


for linha in tabela.index:
    # Passo 4: Cadastrar produto
    #codigo
    pyautogui.click(x=386, y=329) #clicar no campo do código
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")

    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab")
    pyautogui.press("enter")   
    pyautogui.scroll(5000)  
    