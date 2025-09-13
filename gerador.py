import secrets
import string
import math
import argparse
from random import SystemRandom

# Caracteres ambíguos que podem ser excluídos
AMIBGUOUS = set("Il1O0`\"'.,;:|\\/[]{}()<>")

def build_pool(include_lower=True, include_upper=True,include_digits=True, include_symbols=True, exclude_ambiguous=False):
    # Cria conjunto de caracteres possíveis para a senha
    pool = ""
    classes = {}

    if include_lower:
        classes["lower"] = string.ascii_lowercase
        pool += classes["lower"]
    if include_upper:
        classes["upper"] = string.ascii_uppercase
        pool += classes["upper"]
    if include_digits:
        classes["digits"] = string.digits
        pool += classes["digits"]
    if include_symbols:
        classes["symbols"] = "!@#$%^&*()-_=+[]{}<>?/"
        pool += classes["symbols"]

    # Remove caracteres ambíguos caso seja pedido
    if exclude_ambiguous:
        pool = "".join(ch for ch in pool if ch not in AMIBGUOUS)
        for k in list(classes.keys()):
            classes[k] = "".join(ch for ch in classes[k] if ch not in AMIBGUOUS)

    return pool, classes

def estimate_entropy(pool_size, length):
    # Calcula a entropia aproximada da senha
    if pool_size <= 0 or length <= 0:
        return 0.0
    return length * math.log2(pool_size)

def generate_password(length=16, pool=None, classes=None, require_each=True):
    # Gera a senha final com base no pool escolhido
    if pool is None or len(pool) == 0:
        raise ValueError("Pool de caracteres vazio.")

    if require_each and classes:
        # Garantir pelo menos 1 caractere de cada classe
        required = [secrets.choice(chars) for chars in classes.values() if chars]
        if len(required) > length:
            raise ValueError("Tamanho muito pequeno para incluir todas as classes.")
        remaining = [secrets.choice(pool) for _ in range(length - len(required))]
        pwd_list = required + remaining
        SystemRandom().shuffle(pwd_list)
        return "".join(pwd_list)
    else:
        return "".join(secrets.choice(pool) for _ in range(length))

def main():
    parser = argparse.ArgumentParser(description="Gerador de senhas seguras")
    parser.add_argument("--length", "-l", type=int, default=16, help="Comprimento da senha (padrão 16)")
    parser.add_argument("--count", "-c", type=int, default=5, help="Quantas senhas gerar (padrão 5)")
    parser.add_argument("--no-lower", action="store_true", help="Remover letras minúsculas")
    parser.add_argument("--no-upper", action="store_true", help="Remover letras maiúsculas")
    parser.add_argument("--no-digits", action="store_true", help="Remover dígitos")
    parser.add_argument("--no-symbols", action="store_true", help="Remover símbolos")
    parser.add_argument("--no-ambiguous", action="store_true", help="Excluir caracteres ambíguos (I l 1 O 0 etc.)")
    parser.add_argument("--no-require", action="store_true", help="Não forçar pelo menos 1 de cada classe")
    args = parser.parse_args()

    include_lower = not args.no_lower
    include_upper = not args.no_upper
    include_digits = not args.no_digits
    include_symbols = not args.no_symbols

    pool, classes = build_pool(include_lower, include_upper, include_digits, include_symbols, args.no_ambiguous)

    if len(pool) == 0:
        print("Erro: pool vazio. Ative ao menos uma classe de caracteres.")
        return

    # Gera senhas
    passwords = []
    for _ in range(args.count):
        pwd = generate_password(length=args.length, pool=pool, classes=classes, require_each=not args.no_require)
        passwords.append(pwd)

    # Exibe os resultados
    for i, p in enumerate(passwords, 1):
        print(f"{i:02d}: {p}")

    print(f"\nEntropia estimada: {estimate_entropy(len(pool), args.length):.2f} bits")

if __name__ == "__main__":
    main()