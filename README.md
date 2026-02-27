# YouTube AI Video Summarizer

Projeto desenvolvido para resumir automaticamente vídeos do YouTube utilizando Inteligência Artificial local com Ollama.

A aplicação coleta automaticamente a transcrição do vídeo por meio da biblioteca youtube-transcript-api, oferece ao usuário diferentes formatos de resumo (simples, em tópicos ou detalhado), processa o conteúdo e gera uma versão estruturada do vídeo utilizando um modelo de linguagem executado localmente com Ollama. Toda a execução acontece na própria máquina, sem dependência de APIs pagas externas.
---

## Tecnologias Utilizadas

- Python 3
- Ollama (IA local)
- youtube-transcript-api
- colorama

---

## Como Funciona

1. O usuário informa o link do vídeo do YouTube.
2. A aplicação coleta automaticamente a transcrição.
3. O texto é enviado para um modelo de IA local (llama3).
4. Um resumo estruturado é gerado e exibido no terminal.

---

## Pré-requisitos

Antes de rodar o projeto, você precisa ter instalado:

- Python 3.13+
- Ollama instalado na máquina: https://ollama.com
- Modelo de IA baixado (llama3):

ollama pull llama3

---

## Instalação

Clone o repositório:

git clone https://github.com/BrunoSlvCh/YouTube-AI-Video-Summarizer-Local-v1.0
cd YouTube-AI-Video-Summarizer-Local-v1.0

Instale as dependências:

pip install -r requirements.txt

---

## Como Executar

python main.py

- Cole o link do video quando solicitado
- Escolha o tipo de resumo desejado (ex: Resumo simples, resumo em tópicos ou resumo detalhado)
- Aguarde até o resumo ser processado e ser exibido no terminal.

---

## Estrutura do Projeto

SUMMARIZE VIDEOS/  
│  
├── main.py  
├── README.md 
└── requirements.txt   

---

## Objetivo do Projeto

Este projeto foi desenvolvido com foco em:

- Integração com APIs externas  
- Utilização de IA local  
- Processamento de texto  
- Boas práticas de organização de projeto  
- Portabilidade para diferentes máquinas  

---

## Próximas Melhorias (Versão 2.0)

- Sistema de chunking para textos longos    
- Métricas de tempo de execução  
- Melhor tratamento de erros  
- Interface gráfica ou versão web  

---

## Autor

Bruno da Silva  
Desenvolvedor em formação com foco em Back-End e Inteligência Artificial.
