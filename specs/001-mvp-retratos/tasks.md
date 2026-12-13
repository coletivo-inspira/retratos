# Backlog executável — MVP Retratos

Cada tarefa deve gerar PR revisável, testes e evidência de aceite. P0 bloqueia piloto externo; P1 depende dos P0 correspondentes. Não iniciar funcionalidades fora do escopo de spec.md.

| ID | Pri | Tarefa | Depende de | Aceite |
|---|---|---|---|---|
| T001 | P0 | Reproduzir ambiente, inventariar migrações/fixtures e criar CI mínimo | — | backend/frontend iniciam; testes e migração limpos registrados |
| T002 | P0 | Segredos, política de senha, sessão/revogação, HTTPS/CORS, limites e recuperação de acesso | T001 | testes de login, expiração, logout/revogação e abuso |
| T003 | P0 | Guardas API e acesso à mídia; revisão de consultas públicas e arquivos versionados | T001 | AC01, AC03, AC10, sem dados reais no Git |
| T004 | P0 | Migração de conta/perfil e representação adulta; autorização por escopo | T002,T003 | AC03,AC05,AC10,AC12 |
| T005 | P0 | Acervo, coleção, localidade e recepção central; atribuições curatoriais | T004 | AC04,AC12; dados legados preservados |
| T006 | P0 | Submissão anônima/autenticada/assistida, procedência e protocolo | T004,T005 | AC02,AC03,AC05 |
| T007 | P0 | Storage privado, original/derivado, validação, limites, hash e backup | T003,T006 | AC01,AC02,AC12 |
| T008 | P0 | Autorizações separadas, fila, curadoria e publicação/restrição auditadas | T005,T006,T007 | AC04,AC09,AC10 |
| T009 | P0 | Galeria, busca territorial, exposição e painel de contribuições | T006,T008 | AC01,AC03,AC11 |
| T010 | P0 | Direitos/denúncia/retirada, revisão de dados legados e revogação de acesso | T008,T009 | AC09 e trilha de tratamento |
| T011 | P0 | Design responsivo, navegação acessível, revisão com brandbook | T009 | AC11; sem inventar identidade visual |
| T012 | P1 | Relatos, comentários, correções, identificações e fila de moderação | T008,T009 | AC06 |
| T013 | P1 | Curtida idempotente, contagem e remoção, sem exposição de identidade | T009 | AC07 |
| T014 | P1 | Convite privado, revogação/expiração e atribuição de cadastro | T002,T004,T009 | AC08 |
| T015 | P0 | Testes de ponta a ponta, privacidade, isolamento, restauração e staging | T001–T011 | AC01–AC05,AC09–AC12; go/no-go documentado |
| T016 | P0 | Validar custodiante, políticas, equipe, capacidade e piloto Bonito/BH | T015 | critérios de saída aceitos; autorização de lançamento separada |
| T017 | P1 | Testar comunidade e liberar incremento conforme capacidade | T012,T013,T014,T015 | AC06–AC08; revisão humana e controle de abuso |

## Primeiro PR de código

T001 + correções iniciais T003 em incrementos pequenos: reproduzir o ambiente, introduzir testes de autorização negativos para rotas sensíveis, corrigir exposição de conteúdo e autenticação do upload, documentar evidência. Separar revisão de dados versionados de qualquer reescrita de histórico. Não fazer migrações destrutivas, mudanças de marca ou integração biométrica neste primeiro PR.

## Definition of done

Código revisado; testes automatizados positivos e negativos; migração/rollback verificados quando aplicável; documentação atualizada; sem segredos/dados reais; autorização no servidor e comportamento de falha seguro; evidência em staging para itens de publicação. PR de documentação não equivale a implementação nem a deploy.
