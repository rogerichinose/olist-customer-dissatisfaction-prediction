# Olist — Predição antecipada de insatisfação em e-commerce

**Machine Learning · Data Science · FastAPI · Responsible AI**

**Autor:** Roger Ichinose | Projeto final TripleTen aprovado em dezembro de 2026.

**API pública:** [Swagger — documentação interativa](https://olist-prediction-api-7n7n.onrender.com/docs) · [Health check](https://olist-prediction-api-7n7n.onrender.com/health)

**Deploy:** Render, via Docker, concluído em 10/12/2026. Demonstração acadêmica em hospedagem gratuita; o primeiro acesso após inatividade pode demorar.

Sistema experimental de priorização de pedidos com risco de avaliações negativas, da integração de dados à disponibilização do modelo por API. O objetivo é orientar a capacidade limitada de atendimento preventivo, não automatizar decisões sobre clientes.

## Resultados em destaque

| Indicador | Resultado |
|---|---:|
| Pedidos elegíveis | 97.808 |
| Features | 27 |
| AP no teste retrospectivo | 0,1806 |
| Prevalência no teste | 10,76% |
| Lift no Top 2.000 | 2,0809 |
| Testes automatizados da API | 10/10 aprovados |

**Tecnologias:** Python, pandas, NumPy, scikit-learn, LightGBM, Optuna, SHAP, FastAPI, Uvicorn, pytest, joblib, Git e Docker e Render.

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

## Status e rastreabilidade

- Reexecução integral do notebook acadêmico em 08/12/2026, sem erros registrados nos outputs salvos.
- Projeto aprovado pelo tutor; extensão de portfólio desenvolvida posteriormente.
- Os três CSVs processados foram conferidos quanto a dimensões, target e ausências na revisão anterior. A recuperação do modelo em 10/12 reproduziu AP e ROC-AUC compatíveis com os resultados aprovados; isso não comprova igualdade individual dos escores.
- A base elegível completa permanece local por precaução de privacidade. Consulte [DATA_LICENSE.md](DATA_LICENSE.md).
- API validada localmente e no Render em 10/12/2026; deploy Docker concluído com sucesso (commit `bdc3655`).

## Resultados operacionais e econômicos

No teste retrospectivo, o modelo otimizado identifica 448 negativos no Top 2.000 (precisão 22,40%, lift 2,0809), contra 437 do modelo de referência. Saldos hipotéticos: conservador −R$ 7.760; central R$ 5.200; otimista R$ 22.880. Eficácia de equilíbrio central: 13,39%. Não são ganhos comprovados.

## Interpretação e disparidades

SHAP sugere investigar complexidade de separação, comunicação do frete e acompanhamento da promessa logística; não determina causalidade nem direção do efeito pela magnitude absoluta. A TPR varia de 17,86% em esportes e lazer a 85,71% em móveis de escritório, entre categorias auditadas. A diferença exige monitoramento prospectivo e investigação de composição e tamanho amostral. O Optuna atingiu os limites superiores de 300 árvores e profundidade 18; ampliar a busca somente em novo protocolo de validação temporal.

## Achados adicionais do EDA

A filtragem geográfica descartou 12.952 registros de coordenadas incompatíveis com a malha estadual. A distância máxima recalculada foi 3.579,24 km. No treino, a maior magnitude de correlação de Spearman com o target foi 0,1294 (item_count). A prevalência varia temporalmente, limitando a generalização.

## Indicadores de negócio
Avaliar lift e precisão em capacidade fixa de alertas, custo por intervenção, redução incremental de avaliações negativas e saldo econômico em teste A/B prospectivo. O critério de avanço é benefício econômico e segurança operacional sustentados, não acurácia isolada.

## Auditoria regional e mitigação experimental

A avaliação regional revelou taxas de alerta desproporcionais: em UFs do Nordeste e no RJ, o tutor destacou taxas de alerta de três a quatro vezes as de SP/MG, mesmo com prevalências semelhantes. Isso pode concentrar contatos desnecessários em certas regiões. Distância, frete e prazo são hipóteses explicativas, não causas demonstradas.

Foi avaliada uma política experimental de limiares por UF, definida na validação com teto de FPR de 20% para grupos elegíveis e limiar global de 0,45 como fallback quando a amostra é insuficiente. A FPR é a proporção de pedidos realmente negativos para o alvo (notas 3–5) que recebem alerta.

| Teste retrospectivo (18.375 pedidos) | Global original | Regional experimental |
|---|---:|---:|
| Alertas | 3.865 | 2.930 |
| Verdadeiros positivos | 657 | 569 |
| Falsos positivos | 3.208 | 2.361 |
| Falsos negativos | 1.321 | 1.409 |
| Precisão | 17,00% | 19,42% |
| Recall | 33,22% | 28,77% |
| FPR | 19,56% | 14,40% |

A política reduziu 847 falsos positivos (26,40%), ao custo de 88 casos positivos adicionais não detectados. No RJ, a FPR caiu de 39,85% para 11,03%; na Bahia, de 44,72% para 11,51%. O Maranhão permaneceu com FPR de 55,06%, ilustrando a limitação do fallback. O teto foi respeitado pelas UFs contempladas no teste, não por todas as UFs.

**Critério proposto de liberação:** avaliar prospectivamente FPR por UF, com suporte amostral e intervalos de incerteza, investigar grupos fora do teto experimental de 20% e não liberar intervenções automáticas nesses grupos sem revisão. Comparar com limiar global de volume equivalente, além de recall, precisão e impacto econômico. A política regional não foi adotada na API e não comprova equidade ou benefício causal.

## API de Machine Learning

A API recebe as 27 features já calculadas de um pedido (não dados brutos), aplica o pipeline serializado e retorna escore, alerta, limiar e política.

```mermaid
flowchart LR
    A[Pedido: 27 features] --> B[FastAPI: validação]
    B --> C[Pipeline: pré-processamento]
    C --> D[Random Forest otimizado]
    D --> E[Limiar global 0.45]
    E --> F[Resposta JSON]
```

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | `/health` | Disponibilidade |
| POST | `/predict` | Previsão |
| GET | `/docs` | Documentação interativa Swagger |

### Execução local

Com Python 3.13 e um ambiente virtual isolado ativo, execute a partir da raiz do repositório:

```bash
cd Olist_API
python -m pip install -r requirements.txt
python -m pip check
python -m pytest test_api.py -v
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Em outro terminal (Bash ou equivalente), na pasta `Olist_API`:

```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/predict -H 'Content-Type: application/json' --data-binary '@example_request.json'
```

Resposta observada no teste HTTP de 10/12/2026:

```json
{"risk_score": 0.7679854920187972, "alert": 1, "threshold": 0.45, "policy": "global_original"}
```

O escore de 76,80% supera o limiar, mas não representa uma probabilidade comprovadamente calibrada. Carregue somente artefatos joblib de origem confiável.

### Evidências de validação

Em ambiente isolado Python 3.13.18, `pip check` não detectou conflitos e os dez testes pytest passaram em 9,02 segundos: health, previsão, campos ausentes e extras, tipos, booleanos, categorias, horário, nulos e documentação. Uvicorn respondeu às requisições HTTP de health e previsão. Evidências em [Olist_validacao_API_local.ipynb](Olist_validacao_API_local.ipynb). A API é uma demonstração acadêmica, não um serviço de produção.

### Deploy e validação pública

O serviço foi publicado no Render em 10/12/2026, a partir do commit `bdc3655`, utilizando Docker e a branch `main`. O painel registrou deploy bem-sucedido e inicialização do Uvicorn.

| Verificação | Resultado observado |
|---|---|
| Build e deploy Docker no Render | Sucesso |
| GET `/health` | HTTP 200; `status: ok`, 27 features |
| GET `/docs` | Swagger acessível |
| POST `/predict` | HTTP 200 |
| Escore local | 0.7679854920187972 |
| Escore remoto | 0.7679854920187972 |
| Diferença absoluta no exemplo | 0 |
| Alerta, limiar e política | Idênticos: 1, 0.45, `global_original` |

A equivalência observada refere-se exclusivamente à requisição de exemplo, não a todo o conjunto de validação. Os dez testes automatizados foram executados localmente; não se afirma que a suíte completa foi executada remotamente.

Para reproduzir a verificação pública, execute na pasta `Olist_API`:

```bash
curl https://olist-prediction-api-7n7n.onrender.com/health
curl -X POST https://olist-prediction-api-7n7n.onrender.com/predict -H 'Content-Type: application/json' --data-binary '@example_request.json'
```

A instância gratuita selecionada possui 0,1 CPU e 512 MB de RAM e pode entrar em suspensão após inatividade. Não há garantia de disponibilidade, desempenho ou capacidade para produção. Não envie dados pessoais ou confidenciais à demonstração pública.

## Organização do repositório

| Caminho | Conteúdo |
|---|---|
| [Olist_entrega1_validada.ipynb](Olist_entrega1_validada.ipynb) | Diagnóstico e preparação |
| [Olist_entrega2_final_validada.ipynb](Olist_entrega2_final_validada.ipynb) | Modelagem e otimização aprovadas |
| [Olist_validacao_API_local.ipynb](Olist_validacao_API_local.ipynb) | Auditoria regional e validação local |
| [Olist_API/](Olist_API/) | Aplicação, testes, modelo, exemplo JSON, dependências e configuração Docker/Render |
| [olist_processed/](olist_processed/) | Treino, validação e teste processados |
| [Relatórios/](Relat%C3%B3rios/) | Transcrições das avaliações acadêmicas, sujeitas à autorização de publicação |
| [Dicionario_Olist.md](Dicionario_Olist.md) | Dicionário de dados |
| [DATA_LICENSE.md](DATA_LICENSE.md) | Licença e atribuição |
| `requirements.txt` | Dependências do notebook acadêmico |

## Próximos passos

A extensão de portfólio está publicada e os endpoints principais foram verificados. Como evolução técnica, ampliar os testes remotos, avaliar latência, concorrência e monitoramento. Para uso operacional, validar disponibilidade temporal das features, calibração, estabilidade regional e benefício incremental em teste prospectivo controlado.
