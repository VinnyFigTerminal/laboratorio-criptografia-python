# Laboratório educativo de criptografia em Python

Adaptação do desafio de ransomware da DIO para estudar criptografia e recuperação de um arquivo fictício, preservando o original. **Este projeto não implementa ransomware**, extorsão ou bloqueio de arquivos do usuário. A aceitação da adaptação depende do responsável pelo curso.

## Objetivos e escopo

Compreender criptografia simétrica autenticada, uso de uma chave de teste, recuperação de conteúdo e documentação técnica. O programa trabalha somente com um texto fictício fixo. Não aceita caminhos de entrada, percorre diretórios, usa a rede, apaga originais ou oculta chaves.

## Arquivos

- `encrypter.py`: cria o exemplo, gera uma chave e grava uma cópia cifrada.
- `decrypter.py`: autentica e recupera o exemplo em um arquivo separado.
- `lab.py`: define o conteúdo fixo, caminhos locais e gravação sem sobrescrita.
- `test_lab.py`: testes isolados de recuperação e preservação dos arquivos.
- `requirements.txt`: dependência do laboratório.
- `.gitignore`: exclui ambiente virtual, chaves e resultados locais do Git.

## Execução no Kali Linux

Requer Python 3.10 ou superior com suporte a ambientes virtuais. Na pasta do projeto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python encrypter.py
python decrypter.py
python -m unittest -v
```

No Windows, crie o ambiente com `python -m venv .venv` e use `.venv\Scripts\python.exe` no lugar de `python` nos comandos seguintes. A instalação da dependência requer acesso à internet; os scripts funcionam localmente.

Após a execução, a pasta `laboratorio/` conterá:

```text
exemplo.txt       original fictício preservado
chave.key         chave de teste local
exemplo.fernet    cópia cifrada autenticada
recuperado.txt   conteúdo recuperado
```

Para repetir a demonstração, use uma nova cópia limpa do projeto. Os scripts recusam sobrescrever artefatos existentes. Se uma execução for interrompida, arquivos parciais podem permanecer; o programa não apaga nada automaticamente.

## Decisões técnicas

Foi utilizado Fernet, da biblioteca `cryptography`, para cifrar e autenticar o conteúdo sem implementar primitivas criptográficas manualmente. A chave é gerada aleatoriamente a cada laboratório novo. A descriptografia rejeita tokens inválidos antes de gravar o resultado, e o conteúdo recuperado é comparado com o exemplo fixo.

A chave fica junto aos artefatos apenas para facilitar o aprendizado. Essa organização não protege dados contra alguém que tenha acesso à pasta. Não publique a pasta `laboratorio/`. O `.gitignore` auxilia o fluxo Git, mas não impede uploads manuais pelo site.

As verificações de caminhos são precauções para este exercício local, não uma barreira contra processos hostis que modifiquem arquivos simultaneamente. Este código não é um produto de proteção de dados. A faixa de versões da dependência é declarada em `requirements.txt`; a versão efetivamente testada foi 45.0.4.

## Testes e evidências

Execute `python -m unittest -v`. Os quatro testes usam diretórios temporários próprios e cobrem:

1. Recuperação idêntica byte a byte, preservação do original e recusa de sobrescrita.
2. Chave incorreta, sem criação do arquivo recuperado.
3. Token adulterado, sem criação do arquivo recuperado.
4. Preservação de um arquivo preexistente.

Validação inicial: quatro testes aprovados no Windows com `cryptography` 45.0.4. Não há alegação de execução no Kali ou conclusão das videoaulas. Capturas opcionais podem ser adicionadas em `images/`, sem mostrar a chave de teste ou informações pessoais.

## Relação com ransomware e prevenção

Criptografia tem usos legítimos. Ransomware utiliza mecanismos de bloqueio ou criptografia para prejudicar o acesso a dados e pode exigir pagamento. Este exercício demonstra somente a transformação reversível de um exemplo controlado. Backups isolados e testados, atualizações e controle de acesso ajudam a reduzir impactos de incidentes.

## Publicação e entrega

Crie um novo repositório público, por exemplo `dio-laboratorio-criptografia-python`, e envie os arquivos deste projeto. Não substitua o repositório do desafio anterior. Conclua as videoaulas, registre seus resultados reais, confirme a adaptação com o curso e envie o link na opção Entregar Projeto.

Descrição sugerida:

> Laboratório educativo de criptografia em Python com Fernet. Cria uma cópia cifrada de um arquivo fictício e recupera seu conteúdo, preservando o original. Inclui testes de integridade, recusa de sobrescrita e documentação técnica, como adaptação do desafio de cibersegurança da DIO.

## Referências

- Enunciado indicado pelo aluno: https://github.com/cassiano-dio/cibersecurity-desafio-ransomware
- Documentação do Fernet: https://cryptography.io/en/latest/fernet/
