# Feedback — Entrega 1

**Data:** 23/11/2026 — 21:38

Transcrição da avaliação fornecida pelo aluno.

Roger, a Entrega 1 está muito boa. Li o notebook pelos outputs, célula por célula, e os números do README batem com o que o código imprime. Adorei seu cuidado com vazamento de dados, e a análise de faltantes também está muito boa.
Acredito que esta primeira parte está muito bem encaminhada. Fiz algumas anotações sobre pequenos pontos que vale a pena rever, mas não precisa reenviar com eles corrigidos agora. Pode seguir para a próxima entrega, com toda a modelagem, e na proxima iteração eu revejo estes pontos da primeira entrega.

1. Um texto ficou com números de uma rodada anterior Na conclusão do 5.14.1 (valores ausentes por conjunto) você escreveu 1.367 (2,35%) no treino, 319 (1,56%) na validação e 157 (0,86%) no teste. O output da célula logo acima mostra 1.275 (2,37%), 297 (1,66%) e 157 (0,85%).
2. A base consolidada não está no repositório O notebook exporta `base_elegivel.csv` e `train.csv` / `valid.csv` / `test.csv` em `olist_processed/`, mas os arquivos não estão aqui. O repo só tem o notebook, o README, o dicionário e o requirements. Se não for muito pesado, acho legal colocar no repositório (se for muito grande ele mesmo vai te impedir).
3. Faltam gráficos no EDA São 4 gráficos no notebook inteiro: distribuição do alvo (duas vezes), heatmap de Spearman e o boxplot do prazo. O restante (outliers, distribuições, sazonalidade, status) está em tabela. As análises são boas, só que ficam difíceis de ler.
4. Coordenadas no estado errado continuam na base No 5.7.9 você calculou a distância de cada CEP até o centro do estado, e a tabela mostra casos dentro do Brasil, mas muito longe do estado declarado: 29925 (ES) com coordenada de Manaus, 70393 e 70910 (DF) no Acre, 68985 (AP) em Santa Catarina. O filtro final (5.7.10) só usou o retângulo do Brasil, então esses CEPs continuam com coordenada errada e entram em `avg_distance_km`. Se achar interessante, pode ser uma limpeza boa de se aplicar.

O restante acredito que esteja muito bom!
Só corrigindo estes pontos, já comece a proxima entrega e, se surgir alguma duvida ou problema, me chame no Discord!

Excelente trabalho!

Vinicius
