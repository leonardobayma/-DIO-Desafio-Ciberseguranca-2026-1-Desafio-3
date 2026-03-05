# Criando um ransomware e um keylogger com python | Desafio DIO de cibersegurança

## Ransomware

A primeira etapa foi definir um ambiente virtual para instalação de bibliotecas no diretório do projeto com o comando:

`python -m venv .venv`

E podemos ativar o ambiente virtual com o comando: `source .env/bin/activate`, e para desativar `deactivate`. Com o ambiente iniciado, agora podemos instalar as dependências com o `pip`

`pip install cryptography`

### Criando o ambiente para testes

Vamos criar também um diretório chamado `test_files` e dentro dele, crie arquivos `.txt` que contenham algum texto legível.

### Dissecando o `ransomware.py`

- A primeira coisa que esse script faz é gerar uma chave para a encriptação e guarda essa chave em um arquivo chamado `key.key`, depois chama uma função para guardar essa chave recém gerada para uma variável.

- Depois ele gera um array com os caminhos dos arquivos do diretório escolhido, com isso já e possível criptografar os arquivos.

- Com os arquivos definidos, ele percorre o array usando a chave gerada para a criptografia.

- Por último, cria um arquivo dando as instruções de como a vítima deve agir

### Dissecando o `decrypt.py`

- A primeira coisa que o script faz é carregar a chave gerada pelo **ransomware.py** para uma variável.

- Depois constrói um array com os arquivos que devem ser descriptografados no diretório escolhido

- Por último, percorre o array descriptografando os arquivos usando a chave carregada

## Keylogger

Para esse programa, também vamos ter que criar um ambiente virtual no diretório do projeto, mas dessa vez, vamos baixar uma biblioteca para captar os inputs do usuário.

`pip install pynput`

Talvez seja necessário instalar o pacote `smtplib`.

### Dissecando o `keylogger.py`

- Ele cria uma lista de teclas que devem ser ignoradas
- Cria um arquivo chamado `log.txt`
- Transcreve os caracteres digitados para o arquivo
- Cria comportamentos para teclas que não tem um caractere como saída

### Dissecando o `keylogger_email.py`

- Define o email e senha usado para enviar os logs comportamentos
- Define uma variável `log` para guardar o texto digitado
- Cria uma função que manda o e-mail e depois redefine a variável `log`
- Define que a função que manda o e-mail deve ser executada a cada 1 minuto
- Faz o mesmo tratamento e transcrição de caracteres do `keylogger.py`

## Como se prevenir

- Manter o firewall e o anti-vírus atualizados
- Monitorar comportamentos de aplicativos
- Reforçar as boas práticas dos usuário
- Caso precise testar algo desconhecido e sem credibilidade, teste em um ambiente controlado, como máquinas virtuais
