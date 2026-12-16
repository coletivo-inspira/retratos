# T002 · Primeiro incremento de autenticação

- O login mantém o retorno Bearer e as rotas existentes. O token passa a expirar em uma hora por padrão e fica vinculado à senha atual. A mudança da senha invalida a sessão anterior; usuários desativados continuam sem acesso.
- A configuração de produção exige `RETRATOS_ENV=production` e uma `SECRET_KEY` aleatória, compartilhada entre os processos do mesmo ambiente. Guarde-a fora do Git e use chaves distintas em desenvolvimento, staging e produção. Sem chave configurada, o processo de desenvolvimento usa uma chave efêmera; reiniciar invalida a sessão.
- Registros e alterações passam a pedir 12 a 128 caracteres e usam PBKDF2-SHA256. Senhas bcrypt legadas válidas até 72 bytes continuam verificáveis; para outras contas legadas será necessário um fluxo assistido aprovado antes do lançamento. A implantação deste incremento, quando autorizada, exige novo login das sessões antigas. Não há migração de banco neste PR.
- Pendências da #4 antes de liberar: revogação individual no logout, limitação distribuída das tentativas, integração HTTPS/CORS nos ambientes alvo e recuperação de conta. Não habilitar um canal de recuperação sem validação.

Teste local, com usuários fictícios a partir da raiz: `PYTHONPATH=src python -m unittest discover -s tests -p test_auth_sessions.py`.
