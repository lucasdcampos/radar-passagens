# Radar de Passagens

## O que esse projeto faz

Armazena e analisa o histórico de preços de passagens aéreas em um banco SQLite, permitindo comparar tarifas por rota e companhia para identificar se o preço atual está barato, na média ou caro.

## Quem é o usuário

Viajantes que querem comprar passagens com mais segurança e precisam saber rapidamente se o valor encontrado é realmente uma boa oferta antes de fechar a compra.

## O que é um Bom Preço

O menor preço disponível na data mais recente é comparado com a média dos últimos 30 dias da rota:

- **Preço Ótimo:** 10% ou mais abaixo da média (desconto real).
- **Preço Justo:** entre 10% abaixo e 10% acima da média (oscilação normal).
- **Preço Alto:** 10% ou mais acima da média (melhor esperar).


## Como rodar
Clone o repo:
```
git clone https://github.com/lucasdcampos/radar-passagens/
```
Gere o banco:
```
python seed.py
```
Expore para JSON:
```
python json_export.py
```
Inicie o servidor HTTP:
```
python -m http.server 8000
```

## Ideias e Evoluções Futuras

- **Melhor dia da semana para viajar:** agrupa o histórico por dia da semana para apontar qual dia costuma ter a menor tarifa, ajudando quem tem flexibilidade de data a economizar sem analisar a tabela linha por linha.
- **Gráfico de evolução de preços:** exibe a curva dos últimos 30 dias junto com a linha da média, facilitando visualizar rapidamente se o valor atual está em queda ou em pico antes de fechar a compra.
- **Ranking de oportunidades entre rotas:** lista no topo da tela os destinos que estão em "Bom preço" no dia, permitindo encontrar promoções de imediato sem testar rota por rota no seletor.
- **Alerta de queda de preço:** notifica o viajante assim que uma rota monitorada atingir pelo menos 10% abaixo da média de 30 dias, eliminando a necessidade de checar o sistema diariamente.
- **Indicador de antecedência ideal:** compara os preços conforme a proximidade da data do voo para orientar o passageiro sobre o melhor momento para comprar ou esperar.
