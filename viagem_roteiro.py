def iniciar_roteiro():
    print("[Módulo Roteiro]: Iniciado.")
    return True 


def atuar_sobre_roteiro(acao, entidade):
    comando = f"{acao}_{entidade}" 

    if comando == "adicionar_destino":
        print("\n-------------------------------------------")
        print("[ATUADOR]: 🤖 Ok, iniciando adição de destino...")
        print("[ATUADOR]: (Simulação) ...Destino adicionado ao seu roteiro.")
        print("-------------------------------------------\n")

    elif comando == "mostrar_roteiro":
        print("\n-------------------------------------------")
        print("[ATUADOR]: 🤖 Certo, buscando seu roteiro do dia...")
        print("[ATUADOR]: (Simulação) ...Seu roteiro para hoje é:")
        print("          - 09:00: Café da manhã no hotel.")
        print("          - 10:30: Visita ao Museu.")
        print("          - 13:00: Almoço no Restaurante Local.")
        print("-------------------------------------------\n")
    
    else:
        print(f"[ATUADOR ROTEIRO]: Erro: Ação '{comando}' não é suportada por este módulo.")