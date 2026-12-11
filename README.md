# Pipeline ETL de Pedidos em Python (JSON para CSV)

Script de automação desenvolvido em **Python puro** (sem dependências externas) para extrair pedidos brutos em formato `JSON`, aplicar regras de higienização e validação de dados, e exportar relatórios limpos em `CSV` prontos para análise financeira ou importação em ERPs.

## Problema Resolvido
Sistemas de vendas e e-commerce frequentemente exportam registros em JSON com inconsistências:
- Nomes de clientes com espaços extras ou formatação irregular;
- Valores numéricos salvos como texto ou com símbolos;
- Pedidos cancelados ou com campos obrigatórios vazios que sujam o fechamento do caixa.

Este pipeline automatiza todo o tratamento em segundos, eliminando trabalho manual em planilhas.

## Funcionalidades
- **Extração (`json`):** Leitura segura de arquivos JSON estruturados com tratamento de encoding (`UTF-8`).
- **Transformação & Limpeza:**
  - Padronização de nomes e e-mails (`strip`, `title`, `lower`);
  - Conversão e validação de valores monetários (`float`);
  - Filtragem de regras de negócio (apenas pedidos com status `aprovado` e valor válido).
- **Carga (`csv.DictWriter`):** Geração automática de arquivo `.csv` estruturado com cabeçalhos padronizados.

## Tecnologias Utilizadas
- Python 3 (Bibliotecas nativas: `json`, `csv`, `pathlib`)

## Como Executar

```bash
# 1. Clone este repositório   
git clone [https://github.com/kallebbunkerquantum/etl-pedidos-python.git](https://github.com/kallebbunkerquantum/etl-pedidos-python.git)

# 2. Acesse a pasta do projeto
cd etl-pedidos-python

# 3. Execute o pipeline
python3 main.py
