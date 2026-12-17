# Decisoes

## Prioridades
Foi priorizado deixar o banco normalizado com as 3 tabelas e restrições como UNIQUE para evitar duplicidade.

Também a criação de um fluxo automatizado via scripts: CSV -> SQL -> JSON -> Frontend

e definir bem a regra do que seria um bom preço para não ter que alterar todo o código depois.

## Onde a IA Errou / Sugestões
A IA Tutora sugeriu detalhar FKs em uma proposta de tabela única, o que não faz sentido já que não havia outras tabelas para referenciar.

Ela sugeriu validar melhor pontos onde poderiam falhar, fiz isso adicionando try-catch no python e no javascript.

## Ficou de fora
Backend real com endpoints, coleta de dados em tempo real