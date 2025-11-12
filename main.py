def Saludo(nombres: str) -> str:
    return f"Hola, {nombres}! Bienvenido a Git."

if __name__ == "__main__":
    nombres = input("¿Tu nombre? ")
    print(Saludo(nombres))
