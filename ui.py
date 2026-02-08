from colorama import Fore, Style, init
init(autoreset=True)

def title(text):
    print(Fore.CYAN + Style.BRIGHT + "\n" + "="*50)
    print(text.center(50))
    print("="*50)

def success(msg):
    print(Fore.GREEN + "✔ " + msg)

def error(msg):
    print(Fore.RED + "✖ " + msg)

def menu(option):
    print(Fore.YELLOW + option)
