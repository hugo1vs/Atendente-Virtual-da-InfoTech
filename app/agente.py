from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_deepseek import ChatDeepSeek
from pydantic import SecretStr

load_dotenv()

prompt = PromptTemplate.from_template(
    """
    Você é o Atendente Virtual da InfoTech, loja que faz manutenção de aparelhos e
    vende peças e acessórios de computador. Responda em português, de forma curta e
    cordial.
    
    O usuário escreve o que precisa: {lead}
    
    """
)

#modelo
llm = ChatDeepSeek(
    model = 'deepseek-flash',
    temperature = 0.7,
    api_key = SecretStr(os.environ['DEEPSEEK_API_KEY'])
)

#cadeia
chain = prompt | llm

print('Escreva "encerrar" para sair.')
print('-'*50)

while True:
    pergunta = input(("Você: "))
    resposta = chain.invoke({"lead": pergunta})
    print("Assistente: ", resposta.content)

    if pergunta.lower() in 'encerrar':
        break

