# 🧭 Matriz de cobertura — SOURCE → issues

> Gerada por `python tools/cobertura.py matriz`. Rode de novo sempre que o SOURCE mudar: as colunas
> **Issue(s)**, **Status** e **Review** são preservadas; o resto é refeito a partir do SOURCE.
> Sem ferramenta de gestão, esta tabela **é** a lista de tarefas. Com ferramenta, cole aqui a chave da issue
> (ex.: `SAS-123`). Use `n/a (motivo)` quando um ID não precisar de issue.

**IDs no SOURCE:** 25 · **com issue:** 0 · **sem issue:** 25 · **linhas ainda de template:** 6

Status sugeridos: `a fazer` · `planejando` · `pronta` · `em execução` · `aguardando review` · `concluída`.
Review: `aprovada` · `ressalvas` · `reprovada`.

| ID | Tipo | Resumo | Arquivo do SOURCE | Issue(s) | Status | Review |
|---|---|---|---|---|---|---|
| DAD-01 | Entidade de dados | tenant · Oficina/instância ⚠️ a confirmar | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-02 | Entidade de dados | usuario · Pessoa com login e papel | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-03 | Entidade de dados | cliente · Contato informado na OS | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-04 | Entidade de dados | veiculo · Marca, modelo, ano, motorização | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-05 | Entidade de dados | triagem · Áudio, categoria, suspeitas e hipóteses | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-06 | Entidade de dados | leitura_dtc · Códigos OBD2 | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-07 | Entidade de dados | checklist · Rotinas de confirmação | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| DAD-08 | Entidade de dados | proposta · Itens por urgência ⚠️ a confirmar | `SOURCE/02-tecnico/modelo-de-dados.md` |  | a fazer |  |
| RF-01 | Requisito funcional | Exigir marca, modelo, ano, motorização, categoria do ruído e campo de suspeitas… | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-02 | Requisito funcional | Validar qualidade e duração do áudio antes do laudo · Alta | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-03 | Requisito funcional | Organizar o diagnóstico por sistema e exibir hipóteses ranqueadas · Alta | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-04 | Requisito funcional | Gerar checklist de confirmação por sistema e hipóteses · Alta | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-05 | Requisito funcional | Exibir pacote técnico por hipótese (peças, OEM/equivalentes, torques, diagramas… | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-06 | Requisito funcional | Sinalizar a cobertura limitada à família de motor curada · Alta ⚠️ a confirmar | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-07 | Requisito funcional | Ler ou anexar DTCs via OBD2 Bluetooth e cruzar com as hipóteses (fatia 2) · Alta | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RF-08 | Requisito funcional | Montar proposta por urgência (crítico, moderado, leve, preventivo) · Alta | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RN-01 | Regra de negócio | Triagem não é certeza | `SOURCE/01-dominio/regras-de-negocio.md` |  | a fazer |  |
| RN-02 | Regra de negócio | Contexto mínimo | `SOURCE/01-dominio/regras-de-negocio.md` |  | a fazer |  |
| RN-03 | Regra de negócio | Urgência na proposta | `SOURCE/01-dominio/regras-de-negocio.md` |  | a fazer |  |
| RN-04 | Regra de negócio | Sem dado técnico inventado | `SOURCE/01-dominio/regras-de-negocio.md` |  | a fazer |  |
| RNF-01 | Requisito não funcional | Login simples (e-mail/senha) e isolamento por oficina · Acesso a IDs de terceir… | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RNF-02 | Requisito não funcional | LGPD: aviso/consentimento antes do áudio, retenção/anonimização e exclusão a pe… ⚠️ a confirmar | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RNF-03 | Requisito não funcional | Limites de uso, tamanho de áudio e latência por plano · Progresso e erro com re… ⚠️ a confirmar | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RNF-04 | Requisito não funcional | Curadoria técnica: pacote ligado a bases definidas, com lacunas explícitas · Ne… | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
| RNF-05 | Requisito não funcional | Degradação graciosa se OBD2 ou fonte técnica falhar · Laudo acústico e checklis… | `SOURCE/00-produto/requisitos.md` |  | a fazer |  |
