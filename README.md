⚙️ Programa Níveis de Alerta de Reservatório 

🧿 Objetivo: Emitir alertas de texto com cores diferenciadas. 💡

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

Este projeto, em Python, foi criado para praticar o uso de biblioteca 
do Python. Foi usada a colorama e importados 2 recursos - Fore e Style.

🀄 O programa emite 5 alertas, cada um em uma cor para destacar o nível do reservatório.



👾 Para o processamento, foi criada uma lista com nível e texto de alerta:
    1. Nível 1: Muito baixo (crítico);
    2. Nível 2: Baixo;
    3. Nível 3: Médio;
    4. Nível 4: Alto;
    5. Nível 5: Muito alto (alerta).

📋 Usamos a biblioteca colorama para personalização da cor do texto:
    1. Nível 1: vermelha;
    2. Nível 2: amarela;
    3. Nível 3: Verde;
    4. Nível 4: Ciano;
    5. Nível 5: Azul.
   
   Criada uma função para definição da cor da mensagem conforme o nível informado.
   
   if nivel[0] == "Nível 1":
        print(Fore.RED + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)
    elif nivel[0] == "Nível 2":
        print(Fore.YELLOW + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)