---
quando_ler: aplicar cálculo, regra ou restrição do negócio
modulo: nucleo   # nucleo | codigo | cowork | multiagente
responsavel: <nome ou time>
modo_de_edicao: IA edita só em PLANEJAMENTO; em EXECUCAO é somente leitura
ultima_revisao: 2026-12-18
---


# ⚙️ Regras de Negócio

> Pré-preenchido no startup a partir da Ficha. `<...>` e `a confirmar` ficam para o PLANEJAMENTO.

## Modelo de cada regra
```
RN-XX — <Nome>
Quando: <condição>
Então: <resultado>
Exceção: <quando não se aplica>
Fonte: <norma/documento/pessoa que valida>
```

## Regras
### RN-01 — Triagem não é certeza
- **Quando:** qualquer resultado de áudio ou OBD2 é exibido
- **Então:** apresentar como hipótese, com aviso de confirmação em bancada ("triagem, não perícia/garantia")
- **Exceção:** nenhuma
- **Fonte:** Ficha §D, §H

### RN-02 — Contexto mínimo
- **Quando:** o usuário pede a triagem
- **Então:** exigir veículo, motorização e categoria do ruído
- **Exceção:** nenhuma
- **Fonte:** Ficha §D, §E (F-R01)

### RN-03 — Urgência na proposta
- **Quando:** a proposta é gerada
- **Então:** separar queixa/risco crítico de sugestão preventiva
- **Exceção:** nenhuma
- **Fonte:** Ficha §D

### RN-04 — Sem dado técnico inventado
- **Quando:** não há fonte curada para peça, código, torque ou diagrama
- **Então:** mostrar "a confirmar"
- **Exceção:** nenhuma
- **Fonte:** Ficha §E, §H

## Cálculos
a confirmar (critério de ranqueamento e probabilidade ainda não definido).
