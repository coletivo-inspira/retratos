# Base de desenvolvimento (T001)

O backend ativo é `src/app` (FastAPI); o frontend é `src/frontend` (Next.js).
`src/backend` e `src/frontend_static` são legados, não executados neste teste.
Use Python 3.12, Node.js 24, Git, Bash e curl. No Windows, use WSL para reproduzir a CI Linux.

## Teste de fumaça
Na raiz do repositório:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-ci.txt
npm --prefix src/frontend ci
bash scripts/smoke_baseline.sh
```

O script usa servidor FastAPI e Next.js em loopback, um banco SQLite temporário
novo, uma chave efêmera local e nenhum dado real. Verifica migração até head,
OpenAPI, timeline vazia e o HTML da home do Next.js. O ambiente temporário é
removido ao sair. As portas padrão são 18000 (API) e 13000 (web). Se estiverem
em uso, ajuste SMOKE_API_PORT e SMOKE_WEB_PORT. O lockfile npm já está no repo;
o requirements-ci.txt fixa as dependências verificadas do backend para a CI.
A verificação não substitui build de produção, testes de autorização ou staging.

## Inventário de migrações e dados

| Revisão | Uso |
|---|---|
| e651577a909f | Esquema inicial de acervo e auditoria |
| 1781bebdc1e4 | Revisão histórica sem operações; manter na cadeia |
| 81d2543caf84 | Criação de histórias vinculadas a fotos |
| a3f5c8d9e1b2 | Usuários, papéis padrão e vínculo de contribuição |

- As migrações criam os três papéis padrão. Não há fotos, cadastros ou contas de exemplo no smoke.
- O SQLite e a mídia já versionados no histórico **não são fixtures aprovadas**.
  A CI não os usa como entrada e não publica artefatos. Não copiar ou regravar
  esses arquivos; revisão de dados preexistentes fica em #5 e #12.
- Há utilitários e testes manuais em `scripts/` e `test_backend.py`; não são
  chamados automaticamente, pois não garantem isolamento do banco existente.
- Não usar a configuração de desenvolvimento contra uma base existente sem
  inventário, backup e autorização. A base verificada aqui é descartável.
