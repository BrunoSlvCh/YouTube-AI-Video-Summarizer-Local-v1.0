from youtube_transcript_api import YouTubeTranscriptApi
from colorama import Fore, init
import ollama

init(autoreset = True)

def resumir_texto(texto, modo): 
    
    if modo == "1":
        prompt = "Faça um resumo simples do texto abaixo:\n\n"

    elif modo == "2":       
        prompt = "Faça um resumo em tópicos dos principais tópicos separados em linhas do texto abaixo (cada tópico com um titulo com um espaçamento entre eles como: 'introdução:', 'principais pontos:', 'conclusão:', bem separados, pulando uma linha ao fim de cada tópico):\n\n"

    elif modo == "3":
        prompt = "Faça um resumo bem detalhado do texto abaixo (com no minimo 900 palavras):\n\n"
        
    else:
        print("Opção inválida. Gerando resumo simples por padrão.")
        prompt = "Faça um resumo simples do texto abaixo:\n\n"

    texto_limitado = texto[:5000]
        
    resposta = ollama.chat(
        model="llama3",
        options={"temperature": 0.2},
        messages=[
            {
                "role" : "system",
                "content": "Responda apenas com um resumo do video completo fornecido. Nunca invente informações. SEMPRE responda em português do Brasil. NÃO DE OPNIÃO, NÃO CRITIQUE, NÃO JULGUE O CONTEÚDO E NÃO ADICIONE INFORMAÇÕES EXTRAS. SEMPRE RESPONDA EM !!!PORTUGUÊS DO BRASIL.!!!! FALE EM PORTUGUÊS DO BRASIL.!!!"
            },
            {
                "role" : "user",
                 "content": f"{prompt}\n\n{texto_limitado}"
            }
        ]
    )

    return resposta["message"]["content"]

def extrair_id(url):
    if "v=" in url:
        return url.split("v=")[1].split("&")[0]
    else:
        return url.split("/")[-1]
    

def pegar_transcricao(video_id):
    try:    
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)

        try:
            transcript = transcript_list.find_transcript(["pt"])

        except:
            transcript = transcript_list.find_transcript(["en"])

        dados = transcript.fetch()

        texto = "".join(trecho.text for trecho in dados)

        return texto
    
    except Exception as e:
        print("Erro ao receber a trasncrição", e)
        return None
    
def main():

    url = input(Fore.BLUE + "\nCole aqui o link do video: ")
    video_id = extrair_id(url)

    print(Fore.WHITE + "\nObtendo transcrição, por favor aguarde...")
    
    print(Fore.RED + "ID do video:", video_id)

    texto = pegar_transcricao(video_id)

    if not texto:
        print("Não foi possivel obter a transcrição")
        return
    
    print(Fore.GREEN + "\nTranscrição obtida com sucesso!")

    print("Escolha o tipo de resumo que deseja gerar: ")
    print("1 - Resumo simples")
    print("2 - Resumo em tópicos")
    print("3 - Resumo detalhado")

    opcao = input("Digite o número da opção desejada: ")

    print(Fore.YELLOW +"\nGerando resumo com IA local...")
    modelo = "llama3"
    print(Fore.CYAN +f"Modelo utilizado: {modelo}\n")

    resumo = resumir_texto(texto, opcao)

    if resumo:
            if opcao == "1":
                print(Fore.GREEN + "\n=== RESUMO SIMPLES ===\n")
            elif opcao == "2":
                print(Fore.GREEN + "\n=== RESUMO EM TÓPICOS ===\n")
            elif opcao == "3":
                print(Fore.GREEN + "\n=== RESUMO DETALHADO ===\n")

            print(resumo)

    print(Fore.GREEN + "\n=== VIDEO RESUMIDO COM SUCESSO! ===\n")

    reiniciar = input(Fore.YELLOW+"Precione 'X' para sair ou qualquer tecla para resumir um novo video: ").lower()

    if reiniciar == "x":
        print(Fore.RED + "\n===== FIM DO PROGRAMA =====")

    else:
        main()

if __name__ == "__main__":
    main()  