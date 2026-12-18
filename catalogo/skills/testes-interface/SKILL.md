---
name: testes-interface
description: Use ao fechar uma fatia com tela: roteiro do fluxo principal e testes de interface.
---
1. Escreva o fluxo principal como roteiro curto: ponto de partida, ações e resultado esperado.
2. Teste de componente para regra visível (validação, estados, permissões por papel); teste de ponta a ponta só para os 2 ou 3 fluxos que geram valor ou receita (cadastro, uso principal, pagamento).
3. Seletores por papel e texto acessível, não por classe. Dados de teste isolados e limpos ao final.
4. Playwright serve para o ponta a ponta; ligue o MCP só na fatia que precisar e desligue depois. Capturas só do fluxo principal: cada imagem consome contexto.
5. Falha repetida de teste instável vira tarefa de correção, não nova tentativa automática.
6. Confira também em largura de celular antes de aprovar.

<!-- Inspirado em ECC (c) 2026 Affaan Mustafa, MIT; texto próprio -->
