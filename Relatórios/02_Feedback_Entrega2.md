# Feedback — Entrega 2

**Data:** 25/11/2026 — 10:26

Transcrição da avaliação fornecida pelo aluno.

Roger, a Entrega 2 chegou e tem muita coisa boa!
Contudo, vou deixar alguns pontos abaixo que podemos melhorar. É pouca coisa, mas para concluir o curso da melhor forma possível, seria melhor corrigir.

1. As conclusões ainda citam números de outra execução

   A leitura qualitativa quase sempre continua certa. Mas quem abre o notebook não tem como saber em qual número confiar, e um aviso dizendo "não use estes números" dentro da própria conclusão anula a conclusão.
   Recomendo executar todo o código e atualizar as conclusões com os números reais no documento todo.

2. Optuna, SHAP e viés estão sem interpretação

   No Optuna, o ganho foi de 0,2657 → 0,2708 de AP (+1,9%), medido na mesma validação usada pra otimizar. No teste: 0,1747 → 0,1806. Isso é ganho de verdade ou ruído? Diga o que você acha e por quê. O melhor trial ficou na borda do espaço de busca. Vale abrir mais o espaço ou comentar.

   No SHAP, as três variáveis estão lá: `item_count`, `total_freight` e `estimated_delivery_days`. Falta dizer o que isso significa pra operação.

   Além disso, sua tabela de "Viés" mostra uma disparidade forte que precisa ser comentada.

3. O impacto financeiro usa o modelo errado

   A seção 8.1 calcula o impacto com `y_proba_test_rf`, que é o Random Forest de referência. O modelo que você escolheu no final (9.2) é o otimizado, e o resumo 12.1 mostra as métricas de um com o impacto do outro

4. O README perdeu informação

   O README novo não tem mais o problema, a variável-alvo, os KPIs nem os achados do EDA. Esses itens estavam na versão anterior e são cobrados na rubrica. O "Status" ainda diz que o notebook não foi executado.

5. A base continua fora do repositório

   Novamente, se conseguir, vale a pena colocar os CSVs dentro do repositório (ou um arquivo "checkpoint" com os dados limpos e unidos)

No geral é isso. Acredito que os pontos 1 a 4 são os mais importantes de corrigirmos agora.
Se tiver alguma duvida, me avise!

Vinicius
