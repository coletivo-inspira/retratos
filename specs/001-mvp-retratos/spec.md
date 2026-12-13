# Retratos — MVP nacional

Status: proposta de implementação para revisão. Base: decisões Q1–Q22 confirmadas; Q23–Q29 tratadas como premissas revisáveis após o pedido de prosseguir. Referências: [glossário](../../GLOSSARY.md), [ADRs](../../docs/adr/), [registro de decisões](../../docs/decisoes-e-questoes-abertas.md).

## Objetivo

Receber fotografias e memórias de qualquer localidade brasileira, preservá-las com procedência e autorização de guarda, e disponibilizar gratuitamente somente registros aprovados e autorizados. Bonito-MS é o acervo pioneiro; Bonito e Belo Horizonte são os primeiros polos de mobilização. O lançamento não depende de uma equipe local em cada município.

## Jornadas prioritárias

| ID | História e resultado observável | Prioridade |
|---|---|---|
| US01 | Visitante consulta galeria, busca, filtros territoriais e detalhe público sem conta. | P0 |
| US02 | Adulto cria conta, confirma acesso, entra, sai e acompanha suas próprias contribuições. | P0 |
| US03 | Visitante ou conta autenticada envia foto, origem, localização aproximada, fonte e condições de guarda/divulgação; recebe comprovante e submissão restrita. | P0 |
| US04 | Curador da fila central ou acervo autorizado avalia, solicita ajuste, aceita para guarda, rejeita ou publica; decisão tem justificativa e trilha de autoria. | P0 |
| US05 | Adulto pode contribuir em nome de outro adulto mediante autorização verificável e revogável; o sistema distingue operador, perfil representado e fonte. | P0 |
| US06 | Usuário sugere correção, identificação ou relato; versões coexistem, moderação e aprovação humana antecedem exposição. | P1 |
| US07 | Usuário comenta e curte; comentário fica pendente, curtida é removível e contagem pública não representa verdade histórica. | P1 |
| US08 | Usuário compartilha convite privado; novo usuário pode cadastrar-se sem aceitar identificação, marcação ou fornecer biometria. | P1 |
| US09 | Pessoa solicita correção, restrição ou retirada de publicação; equipe registra e trata pedido sem apagar indevidamente a história documental. | P0 |
| US10 | Curador de um acervo não altera registros sob outra custódia sem delegação explícita. | P0 |

P0 = núcleo obrigatório antes do piloto externo. P1 = primeira entrega comunitária após P0 estável; pode integrar a abertura nacional desde que testado.

## Requisitos funcionais

- RF01: conta global e perfil pessoal separados; vínculo de representação com escopo, estado, evidência mínima protegida, validade e revogação. Parentesco não concede poderes. Verificar autorização no servidor em cada ação assistida. No MVP, não habilitar autocadastro infantil ou operação representada de menores até existir fluxo validado; prever acolhimento humano sem prometer liberação automática.
- RF02: registrar origem, fonte, operador (se autenticado), data de recebimento, data histórica aproximada quando conhecida, localidade retratada e acervo/coleção independentes. Localidade desconhecida ou histórica é aceitável. Recepção central com custódia definida, nunca criar acervo institucional automaticamente por cidade.
- RF03: contribuição anônima permitida com comprovante opaco sem exposição de dados; contribuição autenticada aparece somente no painel de quem tem direito. Registrar afirmação/autorização de guarda e condições de divulgação separadamente. Não presumir autorização por parentesco, upload, ausência de resposta ou curtida.
- RF04: novos registros ficam não públicos por padrão. Guardar original protegido e derivado de exposição separado; validar tipo/tamanho real do arquivo, remover metadados sensíveis de derivados, deduplicar e aplicar limites. Publicação requer revisão humana, direitos de divulgação e regras sobre pessoas retratadas satisfeitas. Em dúvida, manter restrito. Acesso a mídia deve aplicar os mesmos controles que os metadados.
- RF05: estados conceituais de recebimento, avaliação, aceitação para guarda, rejeição e publicação separados da visibilidade; retirada de publicação não equivale a excluir original. Auditoria registra ator, perfil representado se houver, ação, escopo, data, justificativa e mudanças relevantes; não registrar credenciais ou biometria.
- RF06: papéis globais e atribuições por acervo; negação por padrão e verificação no backend. Administração técnica não concede automaticamente autoridade curatorial. Fila central só para atribuições delegadas. Proteger consentimentos, pessoas, relatos não públicos e arquivos.
- RF07: comentários, relatos, correções e sugestões de identificação distinguíveis; guardar versões e fontes. Aprovação não converte depoimento em fato. Triagem manual inicialmente; automatização futura não substitui decisão humana.
- RF08: curtida autenticada e idempotente, remoção permitida; somente contagem pública no primeiro incremento, miniaturas adultas opt-in como evolução P1 se revisão de privacidade aprovar; não exibir nomes, links, listas públicas ou miniaturas de menores.
- RF09: convites privados, revogáveis, expirados por configuração, com token opaco, sem dados pessoais na URL e sem liberar fotografia restrita. Cadastro, aceitação de convite, confirmação de identificação e autorização de publicação são independentes. Registro de origem de convite sem recompensa monetária ou promessa de benefício.
- RF10: busca pública por localidade, data/período, coleção e texto; filtrar direitos e visibilidade em consultas, sugestões, contagens, resultados e caches. Não retornar pessoas não autorizadas. Exposições existentes respeitam a mesma política.
- RF11: adotar o brandbook Inspira (https://brandbook.inspira.dev.br/) como referência; conteúdo não verificado, não inventar tokens de marca nem substituir o visual existente até obter acesso. Acessibilidade, navegação mobile e formulários com linguagem simples.
- RF12: canal para direitos, denúncias e correções com protocolo; ocultação preventiva quando necessário e registro da decisão. Política de retenção, responsáveis e prazos devem ser aprovados antes do lançamento público.

## Fora do escopo desta versão

Reconhecimento ou indexação facial, armazenamento de vetores biométricos, comparação facial, monitoramento, pagamentos, preço por rosto, plano vitalício, créditos resgatáveis, vouchers, recompensas de indicação, ranking histórico por popularidade, abertura internacional operacional, integração automática de instituições. Não exibir chamadas de coleta facial nem prometer recompensa ainda indisponível. Preparar somente limites de domínio; evitar tabelas e serviços especulativos.

## Critérios de aceitação verificáveis

| ID | Dado / quando / então |
|---|---|
| AC01 | Visitante sem conta busca uma cidade; vê somente registros autorizados, inclusive em detalhe, exposição e mídia; nenhuma informação restrita aparece por URL direta, filtro ou cache. |
| AC02 | Visitante envia foto válida; recebe protocolo, contribuição fica restrita, nenhum original é exposto. Duplicata e arquivo inválido são tratados sem revelar dados privados. |
| AC03 | Conta A consulta painel; somente contribuições próprias ou autorizadas aparecem. Conta B não obtém dados de A alterando identificadores. |
| AC04 | Curador de Bonito tenta alterar outro acervo; acesso negado. Curador atribuído publica após revisão e autorização; evento de auditoria identifica responsável. |
| AC05 | Operador age por adulto autorizado; fonte e operador aparecem separadamente no registro interno. Após revogação, novas ações falham. Parentesco sozinho não é suficiente. |
| AC06 | Dois relatos incompatíveis são submetidos; ambos podem ser preservados e aprovados como relatos distintos, com fontes e status de evidência. Comentário pendente não é público. |
| AC07 | Curtida repetida não duplica contagem; retirada funciona; API pública não divulga identidade de quem curtiu. |
| AC08 | Convite expirado ou revogado falha; convite válido não revela conteúdo restrito nem confirma pessoa automaticamente. |
| AC09 | Registro publicado tem acesso revogado; busca, detalhe, exposição e mídia deixam de disponibilizá-lo, com invalidacão de caches e trilha interna. |
| AC10 | Usuário sem papel apropriado recebe 401/403 ou resposta não reveladora ao tentar operações sensíveis; mudança de papel e desativação têm efeito. |
| AC11 | Cadastro e upload funcionam em celular e teclado; telas apresentam erros compreensíveis e estado da submissão; páginas públicas permanecem acessíveis sem login. |
| AC12 | Migração ensaiada preserva registros, hashes, vínculos e originais; restauração testada; contas e dados reais não são incluídos em fixtures ou repositório. |

## Critérios de saída (go/no-go)

Todos P0 e testes associados passam; não há vazamento de conteúdo restrito ou permissão entre acervos; custodiante e responsável operacional identificados, termos de participação e política de privacidade aprovados, processo de direitos e moderação com responsáveis; representação e menores somente nos fluxos validados; segredos e banco real fora do Git, TLS, backups restauráveis, monitoramento e procedimento de incidente. Validar em staging com dados sintéticos; piloto com autorização e capacidade curatorial; abertura nacional somente após aceite. Brandbook revisado antes de redefinir a identidade visual. P1 só é liberado quando seus critérios passarem.

## Métricas sem metas arbitrárias

Submissões legítimas, proporção aceita, tempo de fila, registros autorizados publicados, contribuições por localidade, convites aceitos, retorno dos participantes, incidentes e pedidos de retirada. Não medir sucesso apenas por volume ou curtidas. Definir metas após piloto.
