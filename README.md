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
git clone https://lucasdcampos/radar-passagens/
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