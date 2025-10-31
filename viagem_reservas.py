def iniciar_reservas():
    print("[Módulo Reservas]: Iniciado.")
    return True


def atuar_sobre_reservas(acao, entidade):
    comando = f"{acao}_{entidade}"

    if comando == "verificar_reservas":
        print("\n-------------------------------------------")
        print("[ATUADOR]: 🤖 Consultando suas reservas...")
        print("[ATUADOR]: (Simulação) ...Você tem as seguintes reservas:")
        print("          - [Voo 123] - 05/11/2025 - Confirmado")
        print("          - [Hotel Plaza] - 05/11 a 10/11 - Confirmado")
        print("-------------------------------------------\n")
    
    else:
        print(f"[ATUADOR RESERVAS]: Erro: Ação '{comando}' não é suportada por este módulo.")