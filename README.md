# Atendente-Virtual-da-InfoTech

Agente de atendimento para uma loja de tecnologia que faz manutenção de aparelhos e vende peças e acessórios de computador. Ele tira dúvidas, aconselha os clientes e encaminha as demandas para a equipe.

## **Status**
Em desenvolvimento: só o escopo e o diagrama estão prontos.

## Como funciona

```mermaid
flowchart TD
    A[Lead Chega] --> B[Agente recepciona o Lead]
    B --> C{A loja tem o produto ou faz o serviço?}
    C --> |Sim|D{É peça ou concerto?}
    C --> |Não|E[Diz que a loja não faz e oferece chamar um atendente]
    D --> |Peça|F[Consulta o estoque no banco]
    D --> |Concerto|G[Pergunta aparelho, modelo e defeito]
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
