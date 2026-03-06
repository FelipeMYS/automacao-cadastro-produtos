import pandas as pd
import pyautogui as pag     
import time

pag.PAUSE = 0.3

# Passo 0: Carregar os dados da tabela
tabela = pd.read_csv('produtos.csv')

# Passo 1: Abrir o site
pag.press('win')
pag.write('chrome')   
pag.press('enter')
pag.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pag.press('enter')
time.sleep(3)  # Esperar o site carregar

# Passo 2: Fazer login
pag.click(x=756, y=420)
pag.write('meuemail@gmail.com')
pag.press('tab')
pag.write('dwandoawndoandnl,msm1io2s1209sj921s@@!!!!@@#@$@$%#')
pag.press('tab')
pag.press('enter')
time.sleep(3)  # Esperar o login ser processado

#Passo 3: Cadastrar os produtos
for linha in tabela.index:
    pag.click(x=768, y=313)
    pag.write(str(tabela.loc[linha, 'codigo']))
    pag.press('tab')
    pag.write(str(tabela.loc[linha, 'marca']))
    pag.press('tab')
    pag.write(str(tabela.loc[linha, 'tipo']))
    pag.press('tab')
    pag.write(str(tabela.loc[linha, 'categoria']))
    pag.press('tab')
    pag.write(str(tabela.loc[linha, 'preco_unitario']))
    pag.press('tab')
    pag.write(str(tabela.loc[linha, 'custo']))
    pag.press('tab')
    if str(tabela.loc[linha, 'obs']) != 'nan':
        pag.write(str(tabela.loc[linha, 'obs']))
    pag.press('tab')
    pag.press('enter')
    pag.scroll(5000)

#Passo 4: Espere acabar e seja feliz
