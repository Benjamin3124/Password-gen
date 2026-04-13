import random
import string
from colorama import Fore, Style, init

init(autoreset=True)

RED = Fore.RED
PURPLE = Fore.MAGENTA
CYAN = Fore.CYAN

def generar_password():
    print(f"\n{PURPLE}--- [ GENERADOR DE CONTRASEÑAS PRO ] ---")
    
    try:
        pregunta = input(f"{CYAN}¿De cuántos caracteres quieres la contraseña?: {Style.RESET_ALL}")
        largo = int(pregunta)
        
        if largo < 8:
            print(f"{RED}⚠️  Seguridad baja. Usa 8 o más caracteres.")
            return

        caracteres = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(caracteres) for i in range(largo))
        
        print(f"\n{PURPLE}========================================")
        print(f"{RED} TU CONTRASEÑA: {Style.RESET_ALL}{password}")
        print(f"{PURPLE}========================================\n")
        
    except ValueError:
        print(f"{RED}❌ Error: Por favor, ingresa solo números enteros.")

if __name__ == "__main__":
    generar_password()