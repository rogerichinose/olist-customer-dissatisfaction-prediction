# Relatório de revisão — 08/12/2026

Base: Olist_entrega2_corrigida.ipynb enviado pelo estudante. Revisão estática, sem executar Optuna nem alterar código ou outputs. Foram preservadas as 170 células de código; 7 células Markdown revisadas e uma acrescentada. Notebook validado estruturalmente com nbformat.

## Alterações
- 6.5.7: corrigidos quatro números antigos conforme outputs 326 e 330.
- 5.14.3: não confundir pré-processador ainda não ajustado com garantia de ausência de leakage.
- 5.16: distinguir duplicatas integrais de coincidências nas features exportadas.
- 9.3: explicitar trade-off e critério de escolha.
- 9.4: conclusão econômica explícita vinculada ao candidato final.
- 10.1: registrar magnitudes e escopo da amostra.
- 11.1: quantificar disparidade e explicitar ação.
- 12.2: síntese interpretativa final com recomendação e limites.

## CSVs disponíveis
| Conjunto | Pedidos | Negativos | Células ausentes | Linhas iguais |
|---|---:|---:|---:|---:|
| train | 53699 | 7322 | 2830 | 0 |
| valid | 17914 | 2825 | 600 | 2 |
| test | 18375 | 1978 | 399 | 0 |

Os arquivos têm 27 features e target binário, mesma ordem de colunas, sem IDs de pedido/cliente. A igualdade de linhas sem IDs não prova duplicação de pedidos. A correspondência de cada registro com uma nova execução e a exclusividade de clientes não podem ser verificadas apenas pelos CSVs exportados. Base elegível não incluída.

## Pendências antes do envio
1. Abrir o notebook no Colab e executar todas as células uma vez.
2. Conferir resultados, textos numéricos e CSVs regenerados; atualizar README e status com data real.
3. Preservar requirements.txt, entregas anteriores e relatórios existentes no repositório.
4. Publicar notebook, README e CSVs conferidos; verificar GitHub e enviar URL ao tutor.

A revisão cobre os pontos conhecidos do feedback (consistência, Optuna, SHAP, vieses, impacto, README e CSVs). Não foi localizado texto de feedback posterior ao de 01/12; aprovação não garantida.
