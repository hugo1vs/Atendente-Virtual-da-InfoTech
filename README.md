# Atendente Virtual da InfoTech

Agente de atendimento para uma loja de tecnologia que faz manutenção de aparelhos e vende peças e acessórios de computador. Ele tira dúvidas, aconselha os clientes e encaminha as demandas para a equipe.

## **Status**
Em desenvolvimento: só o escopo e o diagrama estão prontos.

## Como funciona

```mermaid
flowchart TD
    A[Lead Chega] --> B[Agente recepciona o Lead]
    B --> C{A loja tem o produto ou faz o serviço?}
    C --> |Sim|D{É peça ou conserto?}
    C --> |Não|E[Diz que a loja não faz e oferece chamar um atendente]
    D --> |Peça|F[Consulta o estoque no banco]
    D --> |Conserto|G[Pergunta aparelho, modelo e defeito]
    F --> H{Tem em estoque?}
    H --> |Sim|I{Pergunta se o Lead quer seguir com a compra?}
    H --> |Não|K[Informa a próxima remessa]
    K --> J[Oferece uma peça parecida que esteja em estoque]
    I --> |Sim|L[Encaminha para um atendente]
    I --> |Não|M[Encerra com educação]
    G --> N[Encaminha para a equipe]
    J --> I
    E --> P{O lead quer falar com um atendente?}
    P --> |Sim|L
    P --> |Não|M
```

## Primeira versão

- Estoque: consulta o estoque no MySQL por uma ferramenta com SQL, informando a próxima remessa quando o item não estiver disponível.
- Dúvidas e conselhos: pesquisa em sites de referência, com o tom ajustado ao nível de conhecimento do cliente.
- Atendimento humano: a conversa tem três estados (bot, aguardando_humano e humano). O agente não envia mensagens enquanto o atendente não liberar.
- Alternativas: quando a peça não está em estoque, o agente sugere uma parecida que esteja disponível.

## Regras do agente

- Nunca inventar preço, estoque ou data. Se não souber, dizer que vai confirmar com a equipe.
- Em consertos, não prometer preço nem prazo.

## Tecnologias planejadas

- LLM: DeepSeek V4 Flash
- Banco de dados: MySQL

## Próximas versões

- Aviso de chegada de estoque, somente com a autorização do cliente (LGPD)
- RAG para textos como perguntas frequentes, garantia e guias de manutenção
- Banco não relacional para controle das requisições da API

## Como rodar

Será documentado quando houver código.
