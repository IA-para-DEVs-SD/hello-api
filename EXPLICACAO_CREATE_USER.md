# Explicacao da funcao `create_user(user: User)`

A funcao `create_user(user: User)` e um endpoint `POST /users` da API FastAPI responsavel por cadastrar um novo usuario no banco em memoria (`users_db`).

## O que ela faz

1. Declara `global next_id` para poder atualizar o contador global de IDs.
2. Valida se o `id` enviado ja existe em `users_db`.
3. Se encontrar um usuario com o mesmo `id`, interrompe com erro HTTP `400` e mensagem `"ID ja existe"`.
4. Se o `id` recebido for `0`, entende que o cliente nao definiu um ID e gera automaticamente usando `next_id`.
5. Incrementa `next_id` para reservar o proximo ID futuro.
6. Adiciona o usuario na lista `users_db`.
7. Retorna o usuario criado como resposta, com status HTTP `201`.

## Entradas e saidas

- Entrada: um objeto `User` com os campos `id`, `name` e `email`.
- Saida: o proprio objeto `User` criado (modelo de resposta `response_model=User`).

## Observacoes importantes

- O armazenamento e em memoria, entao os dados sao perdidos quando a aplicacao reinicia.
- Como `id` e obrigatorio no modelo `User`, o padrao atual para "gerar automaticamente" depende de enviar `id = 0`.
- A validacao de email aqui depende apenas do tipo `str`; nao ha validacao de formato de email no modelo atual.
