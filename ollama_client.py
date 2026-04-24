#===============================================================================
#ep04 - Chamando a AI pelo código
#Dev4Builders - Série 01 - AI Local do Zero
#===============================================================================
#
# O que este arquivo ensina:
# - O que é uma requisição HTTP na prática
# - Como o Python conversa com uma API REST local
# - Como estruturar uma função reutilizável para chamar a AI
# - Por que separar a lógica de chamada da AI do restante do código é uma boa prática
#
# Requisitos: Ollama rodando localmente, (ep02)
# Modelo: qwen2.5:3b ou qwen3.5:9b (ou qualquer modelo que você tenha instalado)
#
# Para testar:
# python3 ollama_client.py
#===============================================================================

import requests #biblioteca para fazer requisições HTTP
import json #biblioteca para trabalhar com JSON (ler as respostas da API)

#-------------------------------------------------------------------------------
# CONSTANTES
# Centralizamos as informações de conexão e modelo em constantes para facilitar a manutenção
# alterar um modelo ou porta no futuro será mais fácil ( em vez de procurar em todo o código, basta alterar aqui 
#-------------------------------------------------------------------------------

OLLAMA_URL = "http://localhost:11434/api/generate" #URL da API do Ollama (ajuste se necessário)")
MODEL_NAME = "qwen2.5:3b" #Modelo que queremos usar (ajuste para o modelo que você tem instalado)

#-------------------------------------------------------------------------------
# FUNÇÃO PARA CHAMAR A AI
#
# Analogia: pense nessa função como um funcionario de balção.
# Ela recebe o pedido do cliente (prompt), vai até a cozinha (API do Ollama) e traz a resposta (resposta da AI)
#
# Parametros:
# prompt (str): o texto que queremos enviar para a AI (pergunta ou instrução)
# model (str): o modelo que queremos usar (padrão é o definido na constante MODEL_NAME)
#
# Retorna:
# str: a resposta gerada pela AI
# none: se ocorrer algum erro na comunicação com a API
#-------------------------------------------------------------------------------

def perguntar(prompt: str, model: str = MODEL_NAME) -> str | None:
    # Montamos o payload (dados) que vamos enviar para a API
    # é o dicionario que contém as informações que a API precisa para processar nossa requisição
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False #definimos se queremos a resposta em streaming ou não (ajuste conforme necessário)
                        # Se False, a resposta completa será retornada de uma vez.
                        # Se True, a resposta será enviada em partes (útil para respostas longas)
                        # NO ep05 vamos explorar o stream
        #"max_tokens": 100, #limite de tokens na resposta (ajuste conforme necessário)
        #"temperature": 0.7 #controle de criatividade da resposta (ajuste conforme necessário)
    }
    
    try:
        # requests.post() é o equivalente em Python do curl que usamos no terminal
        # Ele envia uma requisição POST para a URL especificada, com o payload em formato JSON.

        response = requests.post(
            OLLAMA_URL,
            json=payload, #conversão automática do dicionário para JSON
            timeout=120 #tempo máximo de espera pela resposta (ajuste conforme necessário)
            )
        # Se o servidor retornou erro (4xx ou 5xx), levantamos uma exceção para tratar o erro
        response.raise_for_status()

        # Se Ollama retornou um Json válido, podemos extrair a resposta da AI
        data = response.json() #conversão da resposta JSON para um dicionário Python
        return data.get("response", "") #retorna a resposta da AI ou string vazia
    
    except requests.exceptions.ConnectionError:
        # Ollama não está rodando ou a URL está errada
        print("Erro: Não foi possível conectar ao Ollama. Verifique se o servidor está rodando.")
        print("Verifique se o seriço está rodando: ollama server")
        return None
    
    except requests.exceptions.Timeout:
        # A requisição demorou mais do que o tempo definido em timeout
        print("Erro: A requisição para o Ollama demorou demais e foi cancelada.")
        print("Tente aumentar o tempo de timeout ou verifique a performance do seu modelo.")
        print("Dica: modelos maiores podem demorar mais para responder, especialmente em hardware limitado.")
        print("Se o problema persistir, considere usar um modelo menor ou otimizar seu ambiente de execução.")
        return None
    
    except KeyError:
        # A resposta da API não contém a chave "response"
        print("Erro: A resposta da API do Ollama não contém a chave 'response'.")
        print("Verifique se o modelo está configurado corretamente e se a API está retornando os dados esperados.")
        print(data) #imprime a resposta completa para ajudar na depuração
        return None
    
# --------------------------------------------------------------------------------
# TESTE DA FUNÇÃO
#
# Este bloco é executado apenas quando rodamos este arquivo diretamente (python3 ollama_client.py)
# Quando outro arquivo importar este módulo, (como o main.py do ep05), este bloco não será executado,
# Evitando chamadas indesejadas à AI durante a importação. Isso é uma prática comum para testar funcionalidades
# De forma isolada no Python.
# --------------------------------------------------------------------------------

if __name__ == "__main__":

    print(f"Modelo configurado: {MODEL_NAME}")
    print(f"Endpoint da API: {OLLAMA_URL}")
    print("-" * 50)    

    # Testamos a função perguntando algo simples para a AI
    pergunta = "Explique o que é uma API em duas frases simples."
    print(f"Pergunta: {pergunta}\n")

    resposta = perguntar(pergunta)

    if resposta:
        print(f"Resposta da AI: {resposta}")
    else:
        print("Não foi possível obter uma resposta da AI.")

    print("-" * 50)

    # Teste 2 - instrução como papel definido 
    # Definir um papel para o modelo no prompt muda sua forma de agir,
    # fazendo com que ele se comporte como um especialista na área, o que pode melhorar a qualidade da resposta.
    # Isso é prompt engineering, um tema que vamos explorar mais adiante na série.
    # Dica: experimente diferentes papéis e veja como a resposta muda. Por exemplo,
    #  "Você é um professor de ciência da computação. Explique o que é uma API para um aluno do ensino médio."  
    # 
    prompt_papel = (
        "Você é um professor de ciência da computação."
        " Explique o que é uma API para um aluno do ensino médio."
    )
    print(f"Pergunta com papel definido: {prompt_papel}\n")

    resposta_papel = perguntar(prompt_papel) 

    if resposta_papel:
        print(f"Resposta da AI com papel definido: {resposta_papel}")