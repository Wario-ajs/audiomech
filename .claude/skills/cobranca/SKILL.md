---
name: cobranca
description: Use em planos, checkout, assinatura ou webhook de pagamento.
---
- Preços só em `planos-e-precos.md`; use o checkout do provedor, sem tocar em dado de cartão.
- Webhook: valide a assinatura, trate repetição (idempotência) e guarde o id do evento.
- O acesso segue o estado confirmado pelo provedor, não o retorno do navegador.
- Teste pagamento, falha, cancelamento e reembolso com chaves de teste.
