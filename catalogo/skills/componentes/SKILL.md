---
name: componentes
description: Use ao estruturar telas: divisão em componentes, estado, formulários e chamadas de dados.
---
- Componente pequeno com uma responsabilidade; reaproveite antes de criar. Extraia só na segunda repetição.
- Estado no menor escopo possível. Dado do servidor fica numa camada de dados (cache e revalidação), não em estado local copiado.
- Formulário: validação com o mesmo esquema do servidor, erro ao lado do campo, botão bloqueado só durante o envio, valores preservados após falha.
- Toda tela com dados trata carregando, vazio, erro e sucesso; ação que altera dado dá retorno claro e permite tentar de novo.
- Regra de negócio fica no servidor; a tela só apresenta e coleta.
- Tipos compartilhados com o contrato da API (`contratos-de-api.md`), sem repetir formatos à mão.

<!-- Inspirado em ECC (c) 2026 Affaan Mustafa, MIT; texto próprio -->
