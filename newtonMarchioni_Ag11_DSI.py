# Programa de Alerta de Nível de Reservatório com cores diferentes
# Objetivo: Importar biblioteca colorama e aplicar seus recursos

# lista com níveis e mensagens
status = [
    ["Nível 1", "Muito baixo (crítico)"],
    ["Nível 2", "Baixo"],
    ["Nível 3", "Médio"],
    ["Nível 4", "Alto"],
    ["Nível 5", "Muito alto (alerta)"],
]

# Importação dos recursos para colorir o texto e resetar o estilo após a impressão.
from colorama import Fore, Style

for nivel in status:
    if nivel[0] == "Nível 1":
        print(Fore.RED + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)
    elif nivel[0] == "Nível 2":
        print(Fore.YELLOW + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)
    elif nivel[0] == "Nível 3":
        print(Fore.GREEN + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)
    elif nivel[0] == "Nível 4":
        print(Fore.CYAN + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)
    elif nivel[0] == "Nível 5":
        print(Fore.BLUE + f"{nivel[0]}: {nivel[1]}" + Style.RESET_ALL)