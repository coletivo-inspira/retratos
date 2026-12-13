# Clarificações do MVP Retratos

**Status:** propostas para revisão. Esta rodada usa o método de triagem do [Spec Kit Clarify](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md); não houve execução do comando nem confirmação individual das respostas. A [especificação](spec.md), o [plano](plan.md), o [backlog](tasks.md) e o [registro de decisões](../../docs/decisoes-e-questoes-abertas.md) continuam sendo a referência. Alterações aprovadas devem voltar aos requisitos, critérios de aceite e issues correspondentes.

## Q23–Q29: o que pode avançar sem decidir pelo responsável

| Premissa | Comportamento proposto, restrito ao MVP | Aceite / limite |
|---|---|---|
| Q23 · Recepção nacional | Receber em fila central; localidade histórica ou desconhecida não cria acervo. Em desenvolvimento, usar custodiante e arquivos sintéticos. | AC02, AC12; não abrir recepção real antes de identificar custodiante e responsável. |
| Q24 · Domínios separados | Localidade retratada, coleção, procedência e acervo custodiante são campos distintos; migração não preenche dados desconhecidos por suposição. | AC04, AC12; alterar localidade não transfere custódia nem autorizações. |
| Q25 · Página territorial | Interpretar página territorial como filtro da galeria pública. | AC01, AC11; não gera instituição, acesso extra ou contagem de registros restritos. |
| Q26 · Curadoria por acervo | Negar por padrão. Um papel global técnico ou o acesso à fila central não basta para decidir sobre outro acervo. Aplicar atribuição explícita e registrar a decisão. | AC04, AC10; testar escopos separados com fixtures. Quem delega na operação real permanece pendente. |
| Q27 · Lançamento em etapas | Teste local e staging sintético antes do piloto; P1 só é liberado após seus critérios e capacidade de atendimento. | #17–#19; publicação só mediante autorização separada. Biometria e comércio fora do MVP. |
| Q28 · Design system | Manter visual existente, corrigir usabilidade e acessibilidade sem inventar tokens nem assumir variantes por território. | #13 / AC11; revisão da identidade visual depende da versão oficial do brandbook. |
| Q29 · Créditos e campanhas futuras | Adiar; não criar saldo, desconto, voucher ou recompensa. Convites só têm atribuição conforme RF09. | AC08; utilizar métricas somente se necessárias para verificar convites, sem pontuação. |

## Decisões para o responsável, por ordem

1. **Custódia:** Qual entidade assume a guarda do acervo de Bonito e da recepção nacional no piloto, e quem pode delegar/revogar os acessos de curadoria em nome dela? **Sugestão:** uma custódia formal com responsáveis identificados; se estiver indefinida, só dados sintéticos. Afeta #7, #10 e #18.
2. **Direitos e retenção:** Quem decide sobre denúncias/retiradas, e quais prazos e destinos do original, derivado, trilha e backups serão aprovados por estado? **Sugestão:** ocultação preventiva quando houver dúvida e retenção conforme política aprovada, sem presumir exclusão, publicação ou guarda indefinida. Afeta #9, #10, #12 e #18.
3. **Capacidade do piloto:** O piloto autorizado começará em Bonito antes da mobilização de BH ou nas duas cidades juntas? Quem cobre fila, direitos e incidentes em cada etapa? **Sugestão:** Bonito primeiro se houver equipe para apenas uma frente; encadear BH e a abertura nacional após o aceite, sem configurar bloqueio territorial permanente. Afeta #18 e #19.
4. **Identidade visual:** Qual é a versão oficial do brandbook e quem aprova mudanças no visual para o piloto? **Sugestão:** manter a apresentação atual até validar a referência. Afeta #13.

A representação de menores segue desabilitada conforme RF01; uma política aprovada será necessária antes de habilitá-la, mas não é uma decisão para liberar teste sintético. Também não se presumem direitos sobre fotos legadas.

## Paralelismo no Git

- **Agora:** #3 (ambiente/testes/CI) e esta clarificação, em branches separadas. Planejar testes sintéticos e mapear dependências não significa implementar funcionalidades bloqueadas.
- **Após #3:** #4 (sessões/configuração) e #5 (autorização das APIs e mídia) têm o mesmo pré-requisito. Combinar o contrato de identidade antes de alterar arquivos compartilhados e revisar juntos se o escopo se sobrepuser.
- **Depois de #4 e #5:** #6 depende de ambas. Seguir o grafo do [backlog](tasks.md) para as demais. Após #11 e seus pré-requisitos, #12 e #13 podem andar em paralelo, separando componentes e políticas compartilhados. #14–#16 são frentes P1 no ponto indicado pelo backlog; #19 depende também do ensaio #17.
- **Abertura:** #17 é ensaio com dados sintéticos, não aprovação de produção. #18 depende de custódia, direitos e capacidade confirmados e de autorização separada de lançamento.
