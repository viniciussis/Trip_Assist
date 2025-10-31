# Assistente de Viagem IA ✈️

Um assistente de voz com IA para planejamento de viagens, focado em automação de roteiros, reservas e lembretes.

Este projeto foi desenvolvido para a disciplina de Inteligência Artificial do **IFBA - Campus Vitória da Conquista** , sob orientação do Prof. Luis Paulo da Silva Carvalho. O objetivo é criar um agente inteligente que utiliza processamento de linguagem natural (NLP) para transcrever comandos de voz e acionar "atuadores" que simulam o gerenciamento de uma viagem.

## 🚀 Tecnologias Utilizadas

* **Python 3**
* **Flask:** Para servir a interface web e o backend.
* **Transformers (Hugging Face):** Para o modelo de Speech-to-Text (ASR).
* **PyTorch:** Biblioteca base para o modelo de IA.
* **NLTK:** Para tokenização e processamento do texto (remoção de stopwords).
* **Unittest:** Para a suíte de testes automatizados.
* **HTML, CSS, JavaScript (Recorder.js):** Para a interface web de captura de áudio.

## ✨ Funcionalidades (Comandos de Voz)

O assistente é treinado para reconhecer e atuar nos seguintes comandos:

* **"Adicionar destino"**
* **"Mostrar roteiro"**
* **"Verificar reservas"**
* **"Definir lembrete"**

## ⚙️ Instalação e Configuração

Siga os passos abaixo para configurar o ambiente e executar o projeto.

### 1. Pré-requisitos

* Python 3.10+
* `pip` (Gerenciador de pacotes do Python)

### 2. Passos de Instalação

1.  **Clone o repositório** (ou baixe os arquivos para um diretório).

2.  **Crie e ative um ambiente virtual** (Recomendado):
    ```bash
    # Criar o ambiente
    python -m venv .venv
    
    # Ativar no Windows
    .\.venv\Scripts\activate
    
    # Ativar no macOS/Linux
    source .venv/bin/activate
    ```

3.  **Instale as dependências** do projeto:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Baixe os pacotes do NLTK:**
    Execute o script `inicializador_nltk.py` para baixar os modelos de linguagem necessários (stopwords, tokenizadores, etc.):
    ```bash
    python inicializador_nltk.py
    ```

## ▶️ Como Executar

O projeto possui dois modos principais de execução.

### Modo 1: Interface Web (Recomendado)

Este modo inicia um servidor Flask e permite que você teste o assistente usando seu microfone diretamente no navegador.

1.  Execute o `assistente.py`:
    ```bash
    python assistente.py
    ```
2.  O terminal mostrará que o servidor está rodando (ex: `http://127.0.0.1:5000`).
3.  Abra este endereço no seu navegador.
4.  Permita o uso do microfone, clique no botão para gravar, fale seu comando e clique novamente para parar. A transcrição e o resultado da ação aparecerão na tela.

### Modo 2: Testes Automatizados (Unittest)

Este modo executa a suíte de testes `testes.py` [cite: 46], que valida toda a pipeline (áudio -> texto -> comando -> validação) usando arquivos de áudio pré-gravados[cite: 47].

1.  **Grave seus áudios:**
    Você precisa gravar 4 arquivos `.wav` com os comandos (ex: "adicionar destino") e salvá-los na pasta `/audios` com os nomes exatos definidos em `testes.py`:
    * `adicionar_destino.wav`
    * `mostrar_roteiro.wav`
    * `verificar_reservas.wav`
    * `definir_lembrete.wav`

2.  Execute o arquivo `testes.py`:
    ```bash
    python testes.py
    ```
3.  O terminal exibirá o resultado dos 5 testes (1 de setup, 4 de comandos).
