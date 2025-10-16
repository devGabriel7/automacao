import pyautogui # biblioteca de automação
import time # biblioteca de tempo
import pandas # biblioteca de manipulação de dados


pyautogui.PAUSE = 0.5
# pyautogui. click -> clicar em um local da tela
# pyautogui. write -> escrever um texto
# pyautogui. press -> apertar uma tecla
# pyautogui. hotkey -> apertar uma combinação de teclas

# passo 1: entrar no sistema da empresa - https://dlp.hashtagtreinamentos.com/python/intensivao/login.
# abrir o navegador

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")



# entrar no site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
#esperar a página carregar
time.sleep(3)

# passso 2: fazer login 
pyautogui.click(x=740, y=375)
pyautogui.write("testeautomatizado@gmail.com")

# PREENCHER SENHA:
pyautogui.click(x=687, y=486)
pyautogui.write("123456")

#botão entrar
pyautogui.click(x=983, y=542)
# esperar de 3s 
time.sleep(3)


# passo 3: importar base de dados
tabela = pandas.read_csv("produtos.csv")

print(tabela)


#  passo 4: cadastrar produtos:

for linha in tabela.index:
    pyautogui.click(x=664, y=257)  # Garante que sempre começa no campo código
    time.sleep(0.5)  # Pequeno delay para garantir que o campo está ativo

    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)

    pyautogui.press("tab")
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)

    pyautogui.press("tab")
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)

    pyautogui.press("tab")
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)

    pyautogui.press("tab")
    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)

    pyautogui.press("tab")
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)

    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]

    if not pandas.isna(obs):  # Corrigido para não escrever "nan"
        pyautogui.write(str(obs))

    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.scroll(10000)


# passo 5 : repetir o passo 4 para todos os produtos
 # sempre que for começar um projeto escreva em pt-br os passos dele.
 #nan -> not a number -> valor vazio




