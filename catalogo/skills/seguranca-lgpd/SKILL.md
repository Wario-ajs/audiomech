---
name: seguranca-lgpd
description: Use em login, permissões, entrada de usuário, upload, segredos ou dados pessoais.
---
- Segredos só em variáveis de ambiente; `.env` fora do git.
- Valide entrada por esquema; consultas parametrizadas; HTML do usuário higienizado.
- Sessão em cookie HttpOnly, Secure, SameSite; confira autorização em toda operação sensível; limite de requisições.
- Erro genérico para o usuário; nada de segredo ou dado pessoal em log.
- LGPD: colete só o necessário, registre a finalidade, permita exportar e excluir, e defina prazo de guarda.

<!-- Adaptado de ECC (c) 2026 Affaan Mustafa, MIT -->
