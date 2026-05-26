def suma_entre_posiciones(lista, pi, pf):
    if pi > pf:
        return 0
    return lista[pi] + suma_entre_posiciones(lista, pi + 1, pf)


lista = list(map(int, input("Digite los números separados por un espacio: ").split()))
pi = int(input("Digite posición inicial (PI): ")) -1
pf = int(input("Digite posición final (PF): ")) -1

print(f"Resultado: {suma_entre_posiciones(lista, pi, pf)}")
