---
name: desempenho-web
description: Use antes de publicar uma fatia ou quando uma tela estiver lenta: carregamento e interação rápidos.
---
- Meça antes de otimizar (Lighthouse, aba de rede). Metas iniciais: LCP até 2,5 s, interação até 200 ms, sem deslocamento de layout.
- Imagens no formato e tamanho certos, com dimensões declaradas e carregamento sob demanda fora da primeira dobra.
- Divida o código por rota; não importe biblioteca inteira por uma função. Cada dependência nova precisa de motivo (ver `ponytail`).
- Evite requisições em cascata e repetidas; use cache e paginação em listas.
- Fontes limitadas a 1 ou 2 famílias, com troca segura.
- Registre os números antes e depois na tarefa.

<!-- Inspirado em ECC (c) 2026 Affaan Mustafa, MIT; texto próprio -->
