# Refatoracao sugerida para `create_user`

## Objetivo
Melhorar a legibilidade da funcao `create_user(user: User)` sem alterar seu comportamento e mantendo compatibilidade com Python 3.8+.

## Modificacoes aplicadas

1. Docstring mais descritiva
- Antes: descrevia apenas criacao do usuario.
- Depois: explicita validacao de duplicidade de ID e geracao automatica quando `id == 0`.

2. Validacao de ID duplicado simplificada
- Antes: loop `for` com `if` interno.
- Depois: expressao com `any(...)` e variavel nomeada `id_already_exists`.
- Beneficio: reduz codigo imperativo e melhora leitura da intencao.

3. Geracao de ID com variavel intermediaria
- Antes: atribuicao direta `user.id = next_id`.
- Depois: uso de `generated_id` antes da atribuicao.
- Beneficio: destaca semanticamente o valor gerado e facilita manutencao.

4. Comentario de regra de negocio
- Incluido comentario curto informando a convencao atual: `id=0` indica geracao automatica de ID.

## Trecho refatorado

```python
@app.post("/users", response_model=User, status_code=201, tags=["Users"])
def create_user(user: User):
    """
    Cria um novo usuário, validando duplicidade de ID e gerando ID automático quando necessário.
    """
    global next_id

    id_already_exists = any(existing_user.id == user.id for existing_user in users_db)
    if id_already_exists:
        raise HTTPException(status_code=400, detail="ID já existe")

    # Convencao atual: id=0 indica que a API deve gerar o proximo ID.
    if user.id == 0:
        generated_id = next_id
        user.id = generated_id
        next_id += 1

    users_db.append(user)
    return user
```

## Compatibilidade
- Mantida compatibilidade com Python 3.8+.
- Nao foram usados recursos exclusivos de versoes mais novas.
