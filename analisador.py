def extrair_campo(linha, campo):
    partes = linha.split(" ")
    for parte in partes:
        if parte.startswith(campo + "="):
            return parte.split("=")[1]
    return None

def analisar(caminho):
    try:
        with open(caminho, "r") as f:
            linhas = f.readlines()
    except FileNotFoundError:
        print("Ficheiro nao encontrado")
        return

    falhas_por_usuario = {}
    falhas_por_ip = {}
    todos_usuarios = set()
    usuarios_atacados = set()

    for linha in linhas:
        linha = linha.strip()
        if not linha:
            continue

        usuario = extrair_campo(linha, "user")
        ip = extrair_campo(linha, "ip")

        if usuario:
            todos_usuarios.add(usuario)

        if "FAILED" in linha and usuario and ip:
            usuarios_atacados.add(usuario)
            falhas_por_usuario[usuario] = falhas_por_usuario.get(usuario, 0) + 1
            falhas_por_ip[ip] = falhas_por_ip.get(ip, 0) + 1

    limite = 3
    suspeitos = [nome for nome, total in falhas_por_usuario.items() if total >= limite]
    limpos = todos_usuarios - usuarios_atacados

    ordenado = sorted(falhas_por_usuario.items(), key=lambda item: item[1], reverse=True)

    print("=== RELATORIO DE AMEACA ===")
    print("Ranking de usuarios atacados:")
    for posicao, (nome, total) in enumerate(ordenado, start=1):
        print(posicao, nome, total)

    print("\nRanking de IPs atacantes:")
    ordenado_ip = sorted(falhas_por_ip.items(), key=lambda item: item[1], reverse=True)
    for posicao, (ip, total) in enumerate(ordenado_ip, start=1):
        print(posicao, ip, total)

    print("\nSuspeitos acima do limite", limite, ":", suspeitos)
    print("Usuarios limpos:", limpos)

if __name__ == "__main__":
    analisar("logss.txt")
