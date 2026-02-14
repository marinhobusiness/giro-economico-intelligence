# Projeto de Inteligência Imobiliária: Espírito Santo

Este repositório contém uma base de dados robusta e automatizada sobre o mercado imobiliário do Espírito Santo, focada em Vitória e Vila Velha. Atualizada trimestralmente, serve como base de pesquisa para peritos judiciais, corretores e gestores imobiliários.

## 🏆 Autoridade Técnica
Desenvolvido por um especialista para especialistas. Este projeto visa elevar o padrão de avaliação imobiliária no ES, utilizando dados oficiais e métricas de valorização real.

- **Foco**: Perícia Judicial, Avaliação de Imóveis, Gestão Estratégica.
- **Abrangência**: Grande Vitória (Vitória, Vila Velha, Serra, Cariacica).

## 📊 Metodologia
Os dados são consolidados a partir de:
1. **FipeZap**: Preço médio de venda e locação residencial.
2. **IBGE (IPCA)**: Cálculo de valorização real vs. inflação.
3. **Sinduscon-ES**: Dados de VSO (Venda sobre Oferta) e lançamentos.
4. **Censo Imobiliário**: Panorama semestral da oferta.

## 🚀 Automação
O pipeline utiliza **GitHub Actions** para:
- Coletar dados via APIs oficiais.
- Processar métricas de valorização.
- Atualizar o dataset no **Kaggle** e **GitHub** de forma síncrona a cada 3 meses.

## 📂 Estrutura do Dataset
O arquivo principal `data/es_real_estate_research.csv` contém:
- `city`: Cidade monitorada.
- `date`: Mês de referência.
- `price_m2`: Preço médio do metro quadrado.
- `ipca_variation`: Inflação no período.
- `real_appreciation`: Valorização real (calculada).

---
*Este projeto é uma ferramenta de suporte à decisão. Sempre consulte as normas da ABNT NBR 14653 para laudos de avaliação.*
