# Olist — Predição antecipada de insatisfação

Projeto final do MBA TripleTen — Entrega 2, revisão após feedback.

## Problema e objetivo
Priorizar pedidos aprovados com risco de avaliação de 1 ou 2 estrelas para equipes de operações, logística e experiência do cliente. Unidade de análise: pedido. Target binário `bad_review`: 1 para notas 1–2, 0 para notas 3–5. A previsão pretende utilizar atributos disponíveis no momento da aprovação, antes da logística; a disponibilidade histórica de alguns atributos ainda precisa ser validada.

## Dados e EDA
[Dataset público Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), nove CSVs. A integração preserva 98.577 pedidos avaliados; 97.808 elegíveis, com 14,15% de avaliações negativas. A divisão temporal por aprovação e disponibilidade do target preserva 53.699 pedidos no treino, 17.914 na validação e 18.375 no teste, sem clientes compartilhados. São 27 features. A limpeza geográfica utiliza malhas estaduais do IBGE. As ausências concentram-se em descrição, fotos e distância; a imputação é ajustada no treino. A análise de prazo no treino (um pedido por cliente) mostra diferença média de 1,20 dia, p = 1,23022 × 10⁻²⁶ e probabilidade de superioridade 0,5391: associação fraca, não causal. A prevalência cai de 15,77% na validação para 10,76% no teste.

## KPIs e modelagem
Average Precision (AP) versus prevalência, ROC-AUC, precisão, recall, F1 e lift@K. Baseline, regressão logística, Random Forest e LightGBM. Na reexecução integral de 08/12/2026, RF de referência liderou AP na validação (0,2657); Optuna elevou a AP para 0,2708. No teste retrospectivo, AP passou de 0,1747 a 0,1806. O ganho é modesto e não comprova superioridade estatística. O modelo otimizado apresentou ROC-AUC 0,5848, precisão 17,00%, recall 33,22% e F1 0,2249 no teste, com limiar 0,45. SHAP destaca quantidade de itens, frete e prazo estimado. A auditoria aponta disparidades entre estados e categorias. O impacto financeiro utiliza o modelo otimizado (seção 9.4).

## Execução
Abra `Olist_entrega2_final_validada.ipynb` no Colab, ajuste `data_path`, instale as dependências de `requirements.txt` e execute todas as células. A limpeza consulta a API de malhas do IBGE. Consulte `Dicionario_Olist.md`. O notebook exporta `olist_processed/base_elegivel.csv`, `train.csv`, `valid.csv` e `test.csv`. Antes de publicar, confira licença, conteúdo e tamanho dos arquivos; não publique credenciais ou dados privados.

## Limitações
Dados históricos, ausência de snapshots de catálogo/pagamento, seleção por disponibilidade de avaliações e exclusividade de clientes. O teste já foi consultado, portanto não é prospectivo independente. A otimização reutiliza a validação. Escores não são probabilidades calibradas. Não há impacto causal comprovado; teste A/B proposto, não realizado.

## Status
Revisão após feedback do tutor e reexecução integral em 08/12/2026 concluídas. Os resultados finais foram conferidos nos outputs salvos da nova execução e permaneceram consistentes com a execução anterior. Os três CSVs processados disponíveis no pacote foram conferidos quanto a dimensões, target e ausências na revisão anterior; a correspondência com os arquivos recém-exportados e a publicação da versão atual no GitHub ainda devem ser confirmadas. Aprovação do tutor pendente. A base elegível completa permanece local por precaução de privacidade. Consulte [DATA_LICENSE.md](DATA_LICENSE.md). API e deploy não integram esta entrega.

## Resultados operacionais e econômicos

No teste retrospectivo, o modelo otimizado identifica 448 negativos no Top 2.000 (precisão 22,40%, lift 2,0809), contra 437 do modelo de referência. Saldos hipotéticos: conservador −R$ 7.760; central R$ 5.200; otimista R$ 22.880. Eficácia de equilíbrio central: 13,39%. Não são ganhos comprovados.

## Interpretação e disparidades

SHAP sugere investigar complexidade de separação, comunicação do frete e acompanhamento da promessa logística; não determina causalidade nem direção do efeito pela magnitude absoluta. A TPR varia de 17,86% em esportes e lazer a 85,71% em móveis de escritório, entre categorias auditadas. A diferença exige monitoramento prospectivo e investigação de composição e tamanho amostral. O Optuna atingiu os limites superiores de 300 árvores e profundidade 18; ampliar a busca somente em novo protocolo de validação temporal.

## Achados adicionais do EDA

A filtragem geográfica descartou 12.952 registros de coordenadas incompatíveis com a malha estadual. A distância máxima recalculada foi 3.579,24 km. No treino, a maior magnitude de correlação de Spearman com o target foi 0,1294 (item_count). A prevalência varia temporalmente, limitando a generalização.

## Indicadores de negócio
Avaliar lift e precisão em capacidade fixa de alertas, custo por intervenção, redução incremental de avaliações negativas e saldo econômico em teste A/B prospectivo. O critério de avanço é benefício econômico e segurança operacional sustentados, não acurácia isolada.
