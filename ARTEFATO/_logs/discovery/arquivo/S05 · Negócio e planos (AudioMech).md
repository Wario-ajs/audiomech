# S05 · Negócio e planos (AudioMech)

**Título:** [Negócio] AudioMech: como cobra, planos e preço
**Status:** Concluído · **Hipótese/projeto:** AudioMech (saas-audiomech) · **Data:** 2026-12-18
**Destino na Ficha:** Seção F · **Timebox (dias):** 2
**Labels sugeridas:** `Área: Negócio` · `Tipo: Estudo` · `resultado:validada` · `fonte:gemini` · `estimativa` · `ai-assistida`

## Pergunta
Como o produto ganha dinheiro (ou por que não precisa) e quais planos fazem sentido?

## Hipótese
Uma solução única sob a marca AudioMech, com duas engines/arquiteturas distintas, sustenta: (1) Frente 1 B2B (instância/tenant exclusiva por oficina, franquia mensal ou cotas de uso semanais/horas estilo IA, hardware especializado, implantação e treinamento) e (2) Frente 2 B2C (multi-tenant freemium, laudo completo avulso, afiliados/marketplaces e plano para revenda/compra/leilão), com custo operacional abaixo da receita do plano principal.

## Como estudar (resumo aplicado)
- **Marca e engines:** conceito único, duas engines independentes em stack e foco (bancada/isolamento no B2B vs. escala/conversão no B2C).
- **Frente 1 (B2B Oficinas):** tenant/instância exclusiva; cobrança por franquia mensal de diagnósticos ou cotas semanais/horas (estilo planos de agentes de IA como Claude/ChatGPT); add-ons de hardware especializado, pacotes de implantação e treinamento.
- **Frente 2 (B2C / Revenda & Leilão):** multi-tenant freemium com teto de triagem simples, compra de laudo completo avulso, afiliados/marketplaces e plano específico para revenda, análise de compra e leilão.
- **Provedor e margem:** Asaas como candidato inicial para B2B (Pix/boleto/cartão), mantendo Stripe e Pagar.me como alternativas para cobrança avulsa/B2C ou `ainda não cobra` no piloto. Estimativas de custo/margem sujeitas a confirmação no piloto e nos painéis oficiais.

## Timebox
Até 2 dia(s). Concluído dentro do prazo.

## Saída esperada
Planos (nome, preço, limites), unidade de cobrança, provedor e custo mensal estimado.

## Critério de decisão
**Validada** (condicionada a confirmar custos reais de API, hardware, implantação e isolamento por tenant no piloto).

## Resultado
- [x] Validada   - [ ] Invalidada   - [ ] Inconclusiva   - [ ] Pivô

**Síntese em 3 a 5 linhas (em suas palavras):**
O AudioMech opera como marca e conceito únicos, mas divide a execução em duas engines distintas: Frente 1 B2B (tenant exclusivo, franquia mensal ou cotas semanais/horas, hardware, implantação e treinamento) e Frente 2 B2C (multi-tenant freemium, laudo avulso, afiliados e plano revenda/leilão). A âncora financeira continua no B2B, com Asaas como candidato inicial de cobrança e estimativas de margem pendentes de validação em campo.

## Destino na Ficha
Seção F · [x] atualizada (bloco pronto para colar no Google Docs)

## Fontes
- [ ] Benchmark S02 (FixioCar, Naira Autos, Evo Scanner, vhsys) — conferência de preços oficiais pendente
- [ ] Provedores de cobrança (Asaas, Stripe, Pagar.me) — conferência de taxas no painel oficial pendente
- [ ] Decisões de escopo S03/S04 e separação de engines da sessão S05

**Sessões de chat usadas:** S05 · Negócio e planos (AudioMech)

+++ Pesquisa do Gemini
Consolidação da S05 com separação arquitetural em duas engines sob a marca AudioMech:
- Frente 1 B2B: tenant exclusivo; planos por diagnóstico/mês ou cotas semanais/horas (estilo IA); hardware especializado; pacotes de implantação e treinamento.
- Frente 2 B2C: multi-tenant freemium com limite de diagnósticos simples, laudo completo avulso, afiliados/marketplaces e plano para revenda/compra/leilão.
- Estimativa de referência (100 contas B2B ilustrativas): receita bruta ~R$ 29.900/mês (ticket médio R$ 299), custo operacional estimado ~R$ 5.300/mês (~R$ 53/cliente), margem bruta estimada ~82% antes de impostos, pró-labore, aquisição, CAPEX de hardware e implantação.
- Comparativo de provedores (Brasil, ref. dez/2026): Asaas (recomendado B2B), Stripe Brasil, Pagar.me ou `ainda não cobra` no piloto.
+++