# 📉 Financial Intelligence Pipeline: Da Extração ao Alpha
> **Desenvolvido por Wederson Marinho**  
> *Estrategista de Capital & Data Scientist*

Este repositório documenta a espinha dorsal técnica do meu projeto de inteligência de mercado. A motivação aqui não foi apenas criar um dashboard, mas sim resolver um problema de **latência e confiabilidade** na curadoria de dados para o fechamento diário da B3.

## 🧠 A Tese Técnica
No mercado financeiro brasileiro, a dispersão de dados entre Bacen, B3 e fontes internacionais cria um ruído que prejudica a tomada de decisão rápida. Este pipeline foi desenhado para:
1.  **Eliminar o ruído**: Ingestão via APIs com camadas de validação cruzada.
2.  **Padronização Institucional**: Saída em LaTeX para garantir que o *research* tenha o rigor visual de um relatório do GS ou BTG.
3.  **Alpha Geracional**: Focar em *Stock Picking* baseado em anomalias de volume e variação relativa (Delta %).

## 🛠 Escolhas de Engenharia (Trade-offs)
- **Node.js (Backend/PDF)**: Escolhido pela alta performance em I/O para múltiplas chamadas simultâneas às APIs.
- **React + Recharts**: Para garantir que a visualização de tendência intraday seja fluida e "leve" o suficiente para dispositivos móveis de executivos.
- **TeX Engine**: Optei por não usar geradores automáticos de PDF comuns, preferindo LaTeX pela precisão tipográfica e controle de branding acadêmico.

## 🧬 Metodologia "Data-First"
Minha abordagem de Data Science aqui foca na **Auditabilidade**. Cada ponto de dado (como o fechamento do Ibov) passa por uma função de `sanity check` que compara o valor `spot` com o mercado de futuros, alertando sobre possíveis divergências antes da geração do relatório final.

---
## 📄 Citabilidade e DOI
Como parte do meu compromisso com a transparência técnica na Ciência de Dados:
*[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.SAMPLE.svg)](https://doi.org/10.5281/zenodo.SAMPLE)*

---
*Nota: Este é um repositório de documentação de arquitetura. O motor proprietário reside em ambiente privado para proteção de estratégia.*
