---
quando_ler: criar ou alterar endpoint, webhook ou integração pública
modulo: codigo   # nucleo | saas | codigo | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: AAAA-MM-DD
---


# 🔌 Contratos de API

> 📝 **Como preencher:** substitua o que está entre `< >` e apague as linhas de exemplo quando tiver o conteúdo real.

## Padrões
- Estilo: <REST / GraphQL / tRPC> · Base: `/api/v1` · Formato: JSON
- Autenticação: <ex.: sessão para o app; token por tenant para API pública>
- Erros: `{ "erro": { "codigo": "NOTA_INVALIDA", "mensagem": "..." } }` com status HTTP correto
- Paginação: <ex.: cursor, `limite` máx. 100>
- Versionamento: mudança incompatível = nova versão; nunca quebrar `v1` em uso

## Endpoints
> Cada endpoint e webhook tem um **ID** (`API-nn`): é ele que as issues citam em **Refs**. Nunca reaproveite um número.

| ID | Método | Rota | Quem pode | Entrada | Saída | Observações |
|---|---|---|---|---|---|---|
| API-01 | <método> | <rota> | <papel> | <campos> | <campos> | |
| API-02 | **Exemplo:** POST | `/api/v1/notas` | membro | arquivo XML | `{id, status}` | Assíncrono; status via webhook |

## Webhooks (enviados e recebidos)
| ID | Evento | Direção | Payload | Assinatura/validação | Reenvio |
|---|---|---|---|---|---|
| API-03 | <evento> | <entra/sai> | <campos> | <HMAC?> | <política> |
