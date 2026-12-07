# Orientações para assistentes de IA

- Antes de editar, leia os arquivos relacionados à tarefa e respeite o estilo que já existe no projeto.
- Prefira mudanças pequenas e diretamente ligadas ao pedido; não reescreva arquivos sem necessidade.
- Em código e documentação, use no máximo uma linha em branco entre blocos. Evite dois Enter seguidos.
- Preserve compatibilidade com Windows e Linux quando alterar scripts de automação.
- Não inclua neste arquivo nem em documentos públicos credenciais, tokens, dados privados ou informações pessoais que não sejam necessárias.
- Não execute clones, downloads ou outras ações externas como parte de uma simples edição sem que isso seja solicitado.
- Mantenha o README como apresentação do projeto; registre descrições de commit e listas de alterações em `CHANGE.md` para o usuário copiar.
- Ao atualizar `CHANGE.md`, copie literalmente a versão registrada em `about.zrfi`, incluindo o formato `ano.mês.dia.modificação-no-dia : descrição curta` com dois-pontos e espaços; nunca substitua ` : ` por travessão. Não altere o contador, pois o usuário o atualiza.
- Formate cada registro em `CHANGE.md` com a versão na primeira linha, uma única linha em branco e, em seguida, somente a lista de alterações em itens; não acrescente um parágrafo de descrição geral. Liste as alterações registradas na seção `[ change ]` de `about.zrfi`. Se o usuário pedir para registrar trabalho ainda não listado, resuma apenas as alterações realmente feitas. Se `[ change ]` estiver vazia e não houver esse pedido, considere que o usuário já fez o commit e não invente itens.
- Ao preparar a lista de alterações de `CHANGE.md`, pule arquivos e pastas ignorados pelo `.gitignore`; não registre o próprio `.gitignore` como uma alteração.
- Não registre como item a atualização da versão em `about.zrfi`, pois esse arquivo é alterado em toda versão; use a versão somente no cabeçalho de `CHANGE.md`.
- Sempre que o usuário solicitar uma mudança de versão, compare a versão atual e a nova versão registradas em `about.zrfi`. Se a versão for diferente, apague o `CHANGE.md` anterior e crie um novo registro para a nova versão; se for igual, mantenha o arquivo e apenas atualize o que for solicitado.
- Ao criar um novo `CHANGE.md` por mudança de versão, consulte o estado e o diff do Git para identificar somente as alterações efetivamente feitas desde a versão anterior, excluindo arquivos ignorados pelo `.gitignore` e o próprio `.gitignore`.
