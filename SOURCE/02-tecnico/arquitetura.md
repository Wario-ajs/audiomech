---
quando_ler: criar ou alterar estrutura técnica, dados ou integração
modulo: codigo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# 🏗️ Arquitetura

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Visão geral
App mobile (Expo) na oficina faz a captura guiada e, na fatia 2, lê o OBD2; guarda em fila quando sem internet e envia para a API (FastAPI), que usa Supabase (PostgreSQL, Auth e Storage) e a base curada da 1ª família de motor. A versão web do mesmo projeto Expo atende o desktop para consulta, proposta e administração. Decisão: `06-decisoes/ADR-001-stack-mobile.md`.

## Diagrama
```mermaid
flowchart LR
    M[Mecânico] --> C[App mobile Expo]
    O[OBD2 Bluetooth] --> C
    C --> A[API FastAPI]
    W[Web no desktop - Expo] --> A
    A --> B[(Supabase PostgreSQL + base curada)]
    A --> S[(Supabase Storage)]
    A --> E[Motor de hipóteses: regras + LLM multimodal]
```

## Componentes
| Componente | Responsabilidade | Tecnologia |
|---|---|---|
| App mobile | Captura guiada, checklist, OBD2, fila offline | Expo (React Native) |
| Web | Laudos, proposta, pacote técnico, administração | Expo para web |
| API | Contexto, triagem, checklist, proposta | FastAPI |
| Motor de hipóteses | Filtrar candidatas pela base curada; ordenar e explicar pelo áudio, sem sair da base | Regras na API + LLM multimodal (provedor a confirmar) |
| Dados | Banco, login e áudio | Supabase |

## Integrações e conectores (APIs, ERPs, MCPs)
| Sistema | Criticidade | Fallback |
|---|---|---|
| Áudio multimodal | crítica | fila offline e regravação |
| Catálogos / base curada | crítica | lacuna explícita |
| OBD2 Bluetooth | alta na fatia 2 | acústico ou manual |
| Notificações | média | fila ou exportação manual |
| Asaas | não bloqueia o dia 1 | cobrança manual |

## Modelo de dados (resumo)
Veja `modelo-de-dados.md`.

## Decisões relevantes
Veja `06-decisoes/` — `ADR-001` (stack), `ADR-002` (motor de hipóteses).
