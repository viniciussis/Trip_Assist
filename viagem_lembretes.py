def iniciar_lembretes():
    print("[Módulo Lembretes]: Iniciado.")
    return True


def atuar_sobre_lembretes(acao, entidade):
    comando = f"{acao}_{entidade}"

    if comando == "definir_lembrete":
        print("\n-------------------------------------------")
        print("[ATUADOR]: 🤖 Entendido, definindo lembrete...")
        print("[ATUADOR]: (Simulação) ...Lembrete criado: 'Fazer check-in Voo 123'.")
        print("-------------------------------------------\n")
    
    else:
        print(f"[ATUADOR LEMBRETES]: Erro: Ação '{comando}' não é suportada por este módulo.")