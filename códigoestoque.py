# Sistema simples de estoque em Python

estoque = []
proximo_id = 1

def cadastrar_item():
    global proximo_id
    nome = input("Nome do item: ")
    categoria = input("Categoria: ")
    unidade = input("Unidade (ex.: un, kg, m, cx): ")

    item = {
        "id": proximo_id,
        "nome": nome,
        "categoria": categoria,
        "unidade": unidade
    }
    estoque.append(item)
    print(f"[OK] Item cadastrado com ID {proximo_id}.")
    proximo_id += 1


def listar_itens():
    if not estoque:
        print("\n[!] Estoque vazio.")
        return
    print("\nID   Nome                 Categoria          Unidade")
    print("-------------------------------------------------------")
    for item in estoque:
        print(f"{item['id']:<4} {item['nome']:<20} {item['categoria']:<15} {item['unidade']}")


def excluir_item():
    if not estoque:
        print("\n[!] Não há itens para excluir.")
        return
    try:
        id_excluir = int(input("Digite o ID do item a excluir: "))
    except ValueError:
        print("[!] Entrada inválida.")
        return

    for item in estoque:
        if item["id"] == id_excluir:
            estoque.remove(item)
            print(f"[OK] Item com ID {id_excluir} excluído.")
            return
    print(f"[!] ID {id_excluir} não encontrado.")


def menu():
    while True:
        print("\n========== ESTOQUE ==========")
        print("1) Cadastrar item")
        print("2) Listar itens")
        print("3) Excluir item")
        print("0) Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_item()
        elif opcao == "2":
            listar_itens()
        elif opcao == "3":
            excluir_item()
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("[!] Opção inválida.")


if __name__ == "__main__":
    menu()