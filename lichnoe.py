from colorama import init, Fore, Back, Style
from rich import print
import random 
import requests

init(autoreset=True)

print(f"""[#8d28c7]__________ ________________________    _______  .___ ____  __.
\______   \\_____  \__    ___/  _  \   \      \ |   |    |/ _|
 |    |  _/ /   |   \|    | /  /_\  \  /   |   \|   |      <  
 |    |   \/    |    \    |/    |    \/    |    \   |    |  \ 
 |______  /\_______  /____|\____|__  /\____|__  /___|____|__ \\
        \/         \/              \/         \/            \/[/#8d28c7]""")
weather = requests.get("https://wttr.in/Izhevsk?format=%t+%C").text.strip()

randomint = random.randint(1, 100)

print(f"{Fore.BLUE}Hello World!"
      f"\n{Fore.GREEN}Green!"
      f"\n{Fore.GREEN}Ваше рандомное число: "
      f"{Fore.YELLOW}{randomint}"
      f"\n------------------------"
      f"\nТак же вот погода в ижевске!" f"\n {weather}")