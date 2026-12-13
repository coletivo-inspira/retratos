# Plano técnico do MVP

## Estratégia

Evoluir o monólito FastAPI/SQLAlchemy/Alembic e Next.js existente, em vez de reescrever. A estrutura executável é src/app e src/frontend; src/backend e frontend_static não são alvos primários. Decisão técnica proposta, reversível por revisão. SQLite local; PostgreSQL proposto para staging/produção. Manter migrações versionadas e compatibilidade com dados atuais. Não declarar migração executada sem testes.

## Módulos e modelo conceitual

| Módulo | Entidades candidatas | Invariantes |
|---|---|---|
| Identidade | Conta (evoluir User), Perfil, Representação, atribuição de papel, sessão | Conta não é pessoa retratada; autoridade delimitada; revogação efetiva. |
| Patrimônio | Acervo, Coleção, Foto, ArquivoOriginal, Derivado, Contribuição, Fonte, Localidade | Original preservado; guarda não é publicação; localidade não determina custódia. |
| Direitos e curadoria | Autorização por finalidade, decisão, fila, evidência, evento de auditoria | Negação por padrão; evidências protegidas; histórico rastreável. |
| Comunidade | Interação tipada (comentário/relato/correção/identificação), versão, Curtida, Convite | Pré-moderação, fontes e versões; convite não confirma identidade. |
| Descoberta pública | Projeções de registros publicados | Uma política comum para API, mídia, busca e exposição. |

Não criar bancos separados por cidade. Modelos e nomes físicos são propostas, não contratos finais. Atribuições de curadoria incluem escopo e ações permitidas; não ampliar automaticamente permissões do admin técnico.

## Sequência de incrementos

### 0 — segurança e baseline

- Inventariar execução, migrations e testes; confirmar se arquivos de banco e fotos versionados são sintéticos. Se houver dados reais, tratar exposição, rotacionar credenciais quando aplicável e coordenar remediação de histórico, sem apagamento automático.
- Secret obrigatório fora de desenvolvimento, HTTPS, CORS explícito, limites de login/upload, senhas protegidas, verificação de sessão, revogação e reset de senha seguros; escolher estratégia de sessão após verificar frontend e ambiente. Se cookies, HttpOnly/Secure/SameSite e proteção CSRF; não manter tokens longos em localStorage em produção.
- Aplicar guardas nos endpoints sensíveis já existentes, em particular consentimentos, vínculo de pessoas, histórias e mídia. Corrigir upload autenticado usando contexto da sessão. Centralizar política de acesso por registro.
- CI com lint, testes backend/frontend e migração de banco vazio e cópia sintética. Nada de dados reais nos testes.

### 1 — identidade e território

- Migrar User para conta mantendo IDs e hashes; criar perfis próprios e relações de representação e permissões por escopo. Nunca vincular automaticamente a Person por nome ou rosto.
- Criar acervo pioneiro e recepção central sob custodiante configurado, mapeamento de coleções existentes; localidades nacionais com referência oficial e fallback histórico/desconhecido. Não inventar localidade ou autorização em dados legados.
- Implantar painel de contribuições e proteção de ações por operador/perfil; representação adulta por validação humana mínima, revogação auditada; fluxo de menores desabilitado até política aprovada.

### 2 — preservação e publicação

- Contribuição anônima/autenticada/assistida, registro de procedência e autorizações; protocolo opaco; arquivo original privado, derivado público apenas autorizado.
- Separar estados de guarda e publicação, fila central/local, curadoria, restrição e pedidos de direitos. Revisar consultas públicas e exposição. Restringir registros legados sem direitos confirmados até revisão; não destruir originais.
- Storage privado, URLs controladas, validação real do arquivo, limites, deduplicação, hashes, backups. Definir acesso e retenção com custodiante.

### 3 — comunidade e piloto

- Relatos versionados, comentários e sugestões com moderação humana; curtidas sem identidade pública por padrão; convites privados e atribuição básica. Sem motor financeiro ou facial.
- Interface responsiva mantendo design atual até leitura do brandbook. Páginas de cidade são filtros de descoberta, não criação de acervo.
- Ensaiar deploy em staging; testes de abuso, acessibilidade, isolamento por acervo, revogação, backup/restore. Piloto Bonito/BH com dados autorizados; abertura nacional mediante go/no-go.

## Superfície existente e alterações esperadas

src/app/config/security.py, dependencies/auth.py, routers/auth.py, services/auth_service.py e modelos User/Role: endurecimento e evolução de identidade. routers/photos.py, people.py, consents.py, stories.py, public.py e repositories: autorização e publicação. src/frontend/lib/auth.tsx e páginas login/register/dashboard/contribuir/curadoria: sessão, contexto de perfil, upload, fila e moderação. src/alembic: migrações aditivas e ensaio com legado. README e src/docs: atualizar após código validado.

## Contratos de API candidatos

Manter /auth/register, /auth/login e /auth/me enquanto migrar clientes; /photos/upload e /photos/my evoluem com procedência, perfil e escopo. Criar operações para representação, fila curatorial, publicação/restrição e solicitações de direitos; comunidade terá submissão de conteúdo, reação idempotente e convite. Definir schemas, status e OpenAPI a partir de testes; não confiar em papel, perfil ou acervo fornecido pelo cliente.

## Não funcionais e implantação

Monólito modular, armazenamento privado, segredos por ambiente, migrations e rollback ensaiados, logs mínimos sem conteúdo sensível, backups verificados, métricas de fila, limitação de tráfego. PostgreSQL e storage de objetos são opções propostas; escolher provedor, região e custos antes do deploy. Produção não é autorizada por este PR. Nenhuma IA biométrica, nenhum embedding e nenhuma captura facial.

## Riscos e decisões operacionais pendentes

Custódia institucional e responsáveis, política de direitos/retirada, representação de menores, acesso ao brandbook, capacidade de moderação nacional, orçamento de hospedagem e privacidade. Definir cada um antes da funcionalidade dependente. Priorizar testes de segurança e preservar a simplicidade; não bloquear correções P0 por pendências comerciais.
