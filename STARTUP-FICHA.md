# 🧾 STARTUP-FICHA — iniciar o projeto a partir da Ficha da Hipótese

> **Agente:** leia este arquivo **só** quando o usuário entregar uma Ficha do Discovery (`/startup ficha.md`, "startup com a ficha", arquivo anexado ou colado). Ele substitui as seções 2 e 3 do `STARTUP.md`; o resto do `STARTUP.md` continua valendo (pontuação, diagnóstico, aplicar).
> **Origem da Ficha:** Discovery SaaS (doc 20). Pontuação: seção **H** (C1 a C5). Decisão do Gate: seção **I**.

## 1. Receber
1. Arquivo `.md` no disco: use o caminho. Colada no chat: grave em `ficha-discovery.md` na raiz **só depois** de dizer ao usuário que vai gravar (é o único arquivo criado antes do diagnóstico) ou peça o arquivo.
2. Ficha em Google Docs: peça o download em Markdown (Arquivo → Fazer download → Markdown).

## 1.1 Pasta de discovery (recomendado)
Em vez de um arquivo, o usuário pode entregar a **pasta** (`/startup discovery`), com `ficha.md` e `cards/*.md`.
- `python tools/startup.py ficha discovery` lista os cards e analisa a `ficha.md`.
- Os cards são **referência** para o pré-preenchimento: leia só o card ligado à seção que está preenchendo (problema, features, requisitos, técnico, riscos). A Ficha vale sobre o card em caso de conflito.
- Rode `aplicar` com `--ficha discovery`: a pasta inteira é arquivada em `ARTEFATO/_logs/discovery/arquivo/`. Depois do startup ela não é relida.

## 2. Analisar (sem ler a Ficha inteira duas vezes)
Rode `python tools/startup.py ficha <arquivo>`. A saída traz: respostas do formulário já mapeadas, pontuação e nível pela Ficha, **BLOQUEIOS**, **PENDÊNCIAS**, campos ❔ por seção e o mapa Ficha → SOURCE.
Leia a Ficha em si só para entender o conteúdo das seções que alimentam o pré-preenchimento (seção 4). Sem terminal: aplique as regras abaixo lendo a Ficha.

| Chave | Campo do startup | Onde na Ficha | Bloqueia? |
|---|---|---|---|
| B1 | Nome provisório | §A | **sim** |
| NOME | Nome do repositório | §A | **sim** |
| B2 | Objetivo | §A | **sim** |
| B3 | Quem usa e dor | §B | **sim** |
| B3b | Problema | §B | não (vira pendência) |
| B4 | Prazo da primeira entrega | §A | não (vira pendência) |
| D1 | Stack | §G | não (vira pendência) |
| D2 | Cobrança | §F | não (vira pendência) |
| D3 | Login | §G | não (vira pendência) |
| R2-fora | Fora do escopo | §D | não (vira pendência) |
| R2-regras | Regras inegociáveis | §D | não (vira pendência) |
| R2-metrica | Métrica de sucesso | §F | não (vira pendência) |
| R2-aprova | Quem aprova as entregas | §I | não (vira pendência) |
| R2-planos | Planos e preços | §F | não (vira pendência) |
| R2-papeis | Papéis de usuário | §G | não (vira pendência) |
| R2-dados | Dados pessoais | §G | não (vira pendência) |

**Sempre bloqueiam:** decisão do Gate diferente de Go / Go com condições; Ficha não congelada (v1.0); pontuação C1 a C5 incompleta (quando a Ficha tem a seção); nome do repositório fora da NOMENCLATURA; tipo de projeto de outro template.

## 3. Embasar e questionar (antes de começar)
1. **Há BLOQUEIO?** Pare. Mostre a lista e pergunte **só** isso, em **uma** rodada (ferramenta de perguntas com opções, quando existir). Ficha não congelada ou sem Go só segue com liberação **explícita** do humano, registrada no diagnóstico.
2. **Confira a coerência**, sem inventar: nível pela Ficha × respostas (ex.: Ficha diz "sem online" mas C3 = 2); prazo × escopo do MVP; stack/engine × plataforma; regras inegociáveis × modelo de negócio. Cada incoerência vira **uma** pergunta na mesma rodada ou uma premissa explícita no diagnóstico.
3. **Pendências** (❔, condições do Go, campos não obrigatórios vazios) não bloqueiam: entram em `pendencias-startup.md` como `a confirmar`.
4. Com os bloqueios resolvidos, siga para a **pontuação** (`STARTUP.md` §4, com os C1 a C5 da Ficha) e o **diagnóstico** (§6), acrescentando estas linhas:
```
Fonte: Ficha da Hipótese <arquivo> · versão <v> · decisão <Go | Go com condições>
Nível pela Ficha: <nível> · nível calculado: <nível> · divergência: <não | sim: motivo>
Bloqueios resolvidos: <lista e como> · Liberações explícitas: <nenhuma | quais, por quem>
Pendências da Ficha (a confirmar): <n> itens
```

## 4. Agregar ao projeto (depois do "aprovado")
1. Rode `aplicar` com `--ficha <arquivo>`: a Ficha vai para `ARTEFATO/_logs/discovery/ficha.md` (com `ficha-resumo.md`) e as pendências entram em `pendencias-startup.md`. A Ficha é **histórico**, não SOURCE: o agente não a relê nas sessões seguintes.
2. **Pré-preencha** pelo mapa abaixo, um arquivo por vez, só com o que a Ficha diz (✅). Cada trecho vindo da Ficha registra a origem no `changelog-source.md` (`startup · ficha §X`). Códigos provisórios (`F-01`, `F-R01`, `M-01`) viram IDs novos do framework.

| Seção da Ficha | Arquivo do SOURCE (se existir no nível) |
|---|---|
| A, B | `contexto-master.md` (produto, clientes), `00-produto/visao-e-escopo.md` |
| B (personas, jornada) | `00-produto/personas-e-jornadas.md` |
| C (mercado) | `00-produto/visao-e-escopo.md` (contexto e diferencial) |
| D (features, MVP, fora, regras) | `00-produto/visao-e-escopo.md`, `contexto-master.md` §3 |
| E (requisitos candidatos) | `00-produto/requisitos.md` (cada `F-Rnn` vira `RF-nn`/`RNF-nn` novo, citando a origem) |
| F (planos, cobrança, métrica) | `00-produto/planos-e-precos.md`, `02-tecnico/cobranca-e-assinaturas.md`, `00-produto/metricas-de-produto.md` |
| G (stack, login, papéis, dados, integrações) | `02-tecnico/stack.md`, `autenticacao-e-permissoes.md`, `04-qualidade/seguranca-e-lgpd.md`, `02-tecnico/arquitetura.md` |
| H (riscos, premissas) | `07-operacao/roadmap-e-releases.md` (riscos) e pendências |
| I (decisão, condições) | `ARTEFATO/_logs/pendencias-startup.md` (condições do Go) |

3. O que a Ficha traz e o nível não tem arquivo para guardar: uma linha em `pendencias-startup.md` ("guardar no PLANEJAMENTO: ...") — não crie arquivos fora do nível.
4. Siga para a **rodada de equipamento** (`STARTUP.md` §7, passo 5) usando a stack, a plataforma e as integrações da Ficha.
