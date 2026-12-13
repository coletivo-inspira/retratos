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

## Continuação do incremento 0

T002 (#4) agrupa T018–T021 e T003 (#5) agrupa T022–T025. Preservar os critérios das duas tarefas principais antes de liberar T004. Partir da base #21 e incorporar os incrementos correspondentes de sessão (#23) e privacidade (#22) após revisão. Alinhar o contrato Bearer antes de integrar as duas frentes.

Cada subtarefa é P0 e deve ter PR próprio com testes em ambiente descartável e dados fictícios.

- [ ] T018 Revogação individual de sessões e logout
  - Depende de T001.
  - Persistir sessões Bearer e implementar POST /auth/logout com migração aditiva e reversão testada.
  - Teste positivo — Ao sair de uma sessão, a segunda continua válida.
  - Teste negativo — Recusar sessão revogada ou expirada e invalidar todas após troca de senha.

- [ ] T019 Limitação de tentativas de autenticação e upload
  - Depende de T001.
  - Aplicar limites configuráveis compartilhados entre processos para login e upload.
  - Teste positivo — Aceitar operações dentro da cota e após o fim da janela.
  - Teste negativo — Responder 429 ao exceder o limite mesmo alternando processos, sem gravar uploads recusados.

- [ ] T020 HTTPS, CORS e armazenamento seguro de sessão
  - Depende de T018.
  - Exigir HTTPS, origens explícitas e chave externa fora do desenvolvimento. Manter Bearer em memória e limpar tokens legados.
  - Teste positivo — Validar login, chamadas autenticadas e logout no navegador em origem permitida.
  - Teste negativo — Bloquear origens indevidas, falhar sem chave e exigir novo login após recarregar a página.

- [ ] T021 Recuperação segura de acesso
  - Depende de T018, T019, T020.
  - Usar token temporário de uso único, armazenado como hash. Simular o envio por e-mail e bloquear envio real até validação do canal.
  - Teste positivo — Aceitar uma redefinição válida e revogar todas as sessões anteriores.
  - Teste negativo — Recusar token expirado ou reutilizado e responder de forma indistinguível para contas existentes e inexistentes.

- [ ] T022 Autorização por recurso e isolamento entre contas
  - Depende de T001.
  - Validar no servidor titularidade, papel e conta ativa no painel, consentimentos, vínculos, histórias e curadoria (AC03, AC10).
  - Teste positivo — Permitir leitura própria e operações autorizadas de curadoria por HTTP.
  - Teste negativo — Negar acessos entre contas e operações após remoção de papel ou desativação, sem alterar dados.

- [ ] T023 Autenticação e privacidade do upload
  - Depende de T019, T020, T022.
  - Enviar Bearer pelo frontend quando autenticado e determinar autoria pela sessão em POST /photos/upload.
  - Teste positivo — Associar o envio à conta correta e manter envio sem credencial restrito e sem autor quando permitido.
  - Teste negativo — Recusar credencial inválida sem aceitar como anônimo. Impedir autoria forjada e revelação de registros restritos por duplicidade.

- [ ] T024 Controle de mídia, publicação e invalidação de cache
  - Depende de T022.
  - Aplicar política comum a consultas públicas e mídia nas superfícies existentes. Remover cache obsoleto da timeline e proteger originais (AC01, AC09).
  - Teste positivo — Exibir apenas itens autorizados e derivados permitidos em busca, timeline e detalhe.
  - Teste negativo — Após retirada, negar acesso inclusive por URL direta e com cache previamente aquecido. Nunca servir o original publicamente.

- [ ] T025 Revisão de arquivos versionados e prevenção de exposição
  - Depende de T001.
  - Classificar banco, imagens e demais arquivos versionados sem reproduzir conteúdo sensível. Adicionar controle preventivo no CI e separar eventual saneamento histórico para aprovação.
  - Teste positivo — Aceitar fixtures sintéticas documentadas e registrar classificação sem dados pessoais.
  - Teste negativo — Bloquear amostras simuladas de dados indevidos e segredos. Manter a tarefa aberta se houver material real pendente de saneamento.

## Primeiro PR de código

T001 + correções iniciais T003 em incrementos pequenos: reproduzir o ambiente, introduzir testes de autorização negativos para rotas sensíveis, corrigir exposição de conteúdo e autenticação do upload, documentar evidência. Separar revisão de dados versionados de qualquer reescrita de histórico. Não fazer migrações destrutivas, mudanças de marca ou integração biométrica neste primeiro PR.

## Definition of done

Código revisado; testes automatizados positivos e negativos; migração/rollback verificados quando aplicável; documentação atualizada; sem segredos/dados reais; autorização no servidor e comportamento de falha seguro; evidência em staging para itens de publicação. PR de documentação não equivale a implementação nem a deploy.
