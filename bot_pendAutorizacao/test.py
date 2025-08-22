import pyautogui as mv
from time import sleep

sleep(5)

with open('ID.txt' , 'r') as arquivo:
    for linha in arquivo:
        ID = linha.split(',')[0].strip() # Adicionado .strip() para remover espaços/quebras de linha

        # TODAS AS AÇÕES ABAIXO ESTÃO AGORA CORRETAMENTE INDENTADAS DENTRO DO LOOP 'for'
        # Isso garante que elas se repitam para cada ID no arquivo.

        #printa o id que ta sendo tratado no sistema
        print('Fazendo a tratativa do id: ' + ID) # Adicionado espaço para melhor leitura
        
        #Clica em "Busca:"
        mv.click(268,872, duration=0.5)
        mv.write(ID)
        sleep(2)

        #clicar em "Atualizar"
        mv.click(1565,869, duration=0.5)
        sleep(20)
        
        #Scrollar para baixo
        # Consideração: Se o scroll não funcionar, verifique se a janela correta está em foco
        # ou se o mouse está sobre uma área rolavel.
        mv.scroll(-200) 
        sleep(2)
        
        #clica em "Visualizar"
        mv.click(1837,881, duration=0.5)
        sleep(15)
        
        #clica em "Pendente Autorização"
        mv.click(1673,650, duration=0.5)
        sleep(5)
        
        #clica em "Confirmar"
        mv.click(948,209, duration=0.5)
        sleep(5)
        
        #clica em "OK"
        mv.click(1222,287, duration=0.5)
        sleep(5)
        
        #recarrega pagina
        mv.click(142,92, duration=0.5)
        sleep(9)
        
        mv.click(131,706, duration=0.5)
        #Scrollar para baixo (após todas as ações para um ID)
        # Consideração: Este scroll está fora do loop de ações para o ID,
        # mas ainda dentro do loop principal 'for linha in arquivo:'.
        # Ele será executado para cada ID, após todas as outras ações.
        mv.scroll(500)
        
        print(f"--- Tratativa para ID {ID} concluída. ---")