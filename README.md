# Laboratório de Segurança: Ransomware & Keylogger (Python)

Documentação didática dos scripts desenvolvidos durante o curso, detalhando a arquitetura, o fluxo de execução e o papel de cada função de forma clara e organizada.

> **Aviso Educacional:** Todos os scripts deste projeto foram desenvolvidos exclusivamente para fins de estudo em ambiente controlado (restringindo operações à pasta de testes `test_files`).

---

## Sumário

1. [Módulo 1 — Ransomware (Criptografia e Descriptografia)](#1-módulo-1--ransomware-criptografia-e-descriptografia)
   - [1.1. Script de Criptografia (Ransomware)](#11-script-de-criptografia-ransomware)
   - [1.2. Script de Descriptografia (Decrypt)](#12-script-de-descriptografia-decrypt)
2. [Módulo 2 — Keylogger e Exfiltração por E-mail](#2-módulo-2--keylogger-e-exfiltração-por-e-mail)
   - [2.1. Keylogger Local (`keylogger.pyw`)](#21-keylogger-local-keyloggerpyw)
   - [2.2. Keylogger com Envio por E-mail (`keylogger_mail.py`)](#22-keylogger-com-envio-por-e-mail-keylogger_mailpy)
3. [Dependências e Cuidados](#3-dependências-e-cuidados)
4. [Boas Práticas de Defesa e Prevenção](#4-boas-práticas-de-defesa-e-prevenção)

---

## 1. Módulo 1 — Ransomware (Criptografia e Descriptografia)

Os scripts utilizam a biblioteca `cryptography` com o algoritmo simétrico **Fernet** (onde a mesma chave usada para criptografar é necessária para descriptografar) e a biblioteca padrão `os` para manipulação segura de caminhos e diretórios.

Em ambos os scripts, a constante abaixo garante que os arquivos auxiliares (`.key`, `ransom_message.txt` e a pasta `test_files`) sejam sempre localizados em relação ao diretório onde o script está salvo:

```python
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
```

---

### 1.1. Script de Criptografia (Ransomware)

Responsável por gerar a chave criptográfica, localizar os arquivos dentro da pasta de testes, criptografar seu conteúdo e deixar uma mensagem simulada de resgate.

#### Funções implementadas

| Função | Responsabilidade |
| :--- | :--- |
| `generate_key()` | Gera uma nova chave Fernet e a salva em disco no arquivo `encryption_key.key`. |
| `load_key()` | Lê e retorna os bytes da chave armazenada em `encryption_key.key`. |
| `encrypt_file(file_path, key)` | Lê o arquivo alvo em modo binário, criptografa os bytes com `Fernet` e sobrescreve o arquivo original. |
| `find_files_to_encrypt(directory)` | Percorre recursivamente o diretório alvo e retorna a lista de arquivos elegíveis. |
| `create_ransom_message()` | Cria o arquivo `ransom_message.txt` com o aviso simulado de resgate. |
| `main()` | Orquestra a validação do diretório alvo e todas as etapas da criptografia. |

#### Detalhamento das funções

1. **`generate_key()`**
   - Chama `Fernet.generate_key()` para criar uma chave simétrica segura.
   - Abre `encryption_key.key` em modo de escrita binária (`"wb"`) dentro de `BASE_DIR` e grava a chave.
   - Retorna a chave gerada.

2. **`load_key()`**
   - Abre `encryption_key.key` em modo de leitura binária (`"rb"`) e retorna seu conteúdo em bytes para ser usado na instância do `Fernet`.

3. **`encrypt_file(file_path, key)`**
   - Inicializa `fernet = Fernet(key)`.
   - Lê os dados originais do arquivo (`"rb"`), aplica `fernet.encrypt(original_data)` e grava os dados cifrados de volta no mesmo arquivo (`"wb"`).

4. **`find_files_to_encrypt(directory)`**
   - Utiliza `os.walk(directory)` para percorrer todas as subpastas do diretório informado.
   - Constrói o caminho completo de cada arquivo com `os.path.join(raiz, nome)`.
   - Aplica um filtro de segurança para **não** incluir o próprio script (`os.path.basename(__file__)`) nem arquivos terminados em `.key`.
   - Retorna a lista `list_of_files`.

5. **`create_ransom_message()`**
   - Cria o arquivo `ransom_message.txt` em `BASE_DIR` com codificação `utf-8`, registrando a mensagem de resgate simulada com indicação explícita de que se trata de uma **versão de teste**.

6. **`main()`**
   - Define `target_dir` apontando para `BASE_DIR/test_files` e verifica se a pasta existe com `os.path.isdir(target_dir)`. Se não existir, exibe um erro e encerra a execução.
   - Executa em sequência: `generate_key()` → `load_key()` → `find_files_to_encrypt(target_dir)` → laço chamando `encrypt_file(file_path, key)` para cada arquivo → `create_ransom_message()`.
   - Imprime a confirmação de conclusão no terminal.

---

### 1.2. Script de Descriptografia (Decrypt)

Responsável por carregar a chave gerada anteriormente e reverter a criptografia de todos os arquivos dentro de `test_files`, restaurando seus dados originais.

#### Funções implementadas

| Função | Responsabilidade |
| :--- | :--- |
| `load_key()` | Carrega a chave simétrica salva em `encryption_key.key`. |
| `decrypt_file(file_path, key)` | Lê os dados cifrados, descriptografa com `Fernet` e restaura o arquivo original. |
| `find_files_to_decrypt(directory)` | Lista todos os arquivos da pasta alvo ignorando o script e arquivos `.key`. |
| `main()` | Valida a pasta `test_files` e coordena a restauração dos arquivos. |

#### Detalhamento das funções

1. **`load_key()`**
   - Lê os bytes do arquivo `encryption_key.key` em `BASE_DIR` (deve ser exatamente a mesma chave gerada na etapa de criptografia).

2. **`decrypt_file(file_path, key)`**
   - Inicializa `fernet = Fernet(key)`.
   - Lê o conteúdo cifrado do arquivo (`"rb"`), executa `fernet.decrypt(encrypted_data)` e sobrescreve o arquivo com os dados originais (`"wb"`).

3. **`find_files_to_decrypt(directory)`**
   - Percorre `directory` recursivamente com `os.walk(directory)`.
   - Ignora o próprio script e arquivos `.key`, retornando a lista de arquivos que serão restaurados.

4. **`main()`**
   - Verifica a existência de `BASE_DIR/test_files` com `os.path.isdir(target_dir)`.
   - Carrega a chave com `load_key()`, obtém a lista com `find_files_to_decrypt(target_dir)` e percorre cada item chamando `decrypt_file(file_path, key)`.
   - Exibe `"Arquivos descriptografados com sucesso!"` ao final do processo.

---

## 2. Módulo 2 — Keylogger e Exfiltração por E-mail

Os scripts utilizam a biblioteca `pynput` (`pynput.keyboard`) para monitorar eventos de teclado. No segundo script, são combinadas bibliotecas nativas do Python (`smtplib`, `email.mime.text.MIMEText` e `threading.Timer`) para automatizar o envio periódico das capturas via SMTP.

---

### 2.1. Keylogger Local (`keylogger.pyw`)

Captura as teclas pressionadas pelo usuário e grava tudo localmente no arquivo `./keylog.txt`. A extensão `.pyw` permite que o script seja executado no Windows em segundo plano, sem abrir a janela do terminal.

#### Componentes e funções

| Componente / Função | Responsabilidade |
| :--- | :--- |
| `ignored_keys` | Conjunto (`set`) de teclas de controle/modificação que não devem poluir o log (`Shift`, `Ctrl`, `Alt`, `Caps Lock`, `Cmd/Win`, `Esc`). |
| `on_press(key)` | Função *callback* executada a cada tecla pressionada, responsável por filtrar e gravar o caractere no arquivo. |
| `keyboard.Listener` | Escutador de eventos do teclado que mantém a captura ativa continuamente com `listener.join()`. |

#### Detalhamento do fluxo

1. **Filtragem inicial (`ignored_keys`):**
   - Antes de gravar, `on_press(key)` verifica `if key not in ignored_keys:` para descartar teclas modificadoras e combinações de atalho.
2. **Captura de caracteres (`try`):**
   - Abre `./keylog.txt` em modo de acréscimo (`"a"`, `encoding="utf-8"`) e grava `key.char` (letras, números e símbolos).
3. **Tratamento de teclas especiais (`except AttributeError`):**
   - Teclas que não possuem atributo `.char` disparam `AttributeError` e recebem tratamento específico:
     - `keyboard.Key.space` → grava um espaço (`" "`)
     - `keyboard.Key.enter` → grava uma quebra de linha (`"\n"`)
     - `keyboard.Key.tab` → grava uma tabulação (`"\t"`)
     - `keyboard.Key.backspace` → grava um espaço (`" "`)
     - Demais teclas especiais → registra o nome da tecla entre colchetes (`f"[{key}]"`)
4. **Execução contínua:**
   - `with keyboard.Listener(on_press=on_press) as listener: listener.join()` mantém o programa rodando e escutando o teclado.

---

### 2.2. Keylogger com Envio por E-mail (`keylogger_mail.py`)

Evolução do keylogger anterior que armazena as teclas digitadas em memória (variável global `log`) e envia o conteúdo automaticamente para um e-mail configurado a cada **60 segundos**.

#### Configurações e estado global

- `EMAIL_ADDRESS`: endereço remetente (Gmail).
- `EMAIL_DESTINATION`: endereço destinatário que receberá os logs.
- `EMAIL_PASSWORD`: senha de aplicativo (*App Password*) usada para autenticar no SMTP.
- `log = ""`: string global que acumula o texto digitado entre os intervalos de envio.

#### Funções implementadas

| Função | Responsabilidade |
| :--- | :--- |
| `send_email()` | Monta o e-mail, envia o conteúdo de `log` via SMTP com TLS, zera a variável e agenda o próximo envio em 60s. |
| `on_press(key)` | Captura as teclas pressionadas e atualiza a variável global `log` em memória. |

#### Detalhamento das funções

1. **`send_email()`**
   - Declara `global log` e cria o objeto `MIMEText(log)` configurando `Subject` (`'Keylogger Log'`), `From` e `To`.
   - Conecta ao servidor `smtp.gmail.com` na porta `587`, ativa a criptografia com `server.starttls()`, autentica com `server.login(...)` e envia a mensagem com `server.send_message(msg)`.
   - Usa `try/except Exception as e` para capturar falhas de rede/autenticação sem interromper o programa.
   - Limpa o buffer com `log = ""` para evitar reenvio de dados repetidos.
   - Chama `Timer(60, send_email).start()` para agendar recursivamente o próximo envio após 60 segundos em uma *thread* paralela.

2. **`on_press(key)`**
   - Declara `global log` e tenta concatenar `key.char` diretamente na string (`log += key.char`).
   - No bloco `except AttributeError`, trata as principais teclas especiais:
     - `keyboard.Key.space` → adiciona `" "`
     - `keyboard.Key.enter` → adiciona `"\n"`
     - `keyboard.Key.backspace` → remove o último caractere capturado (`log = log[:-1]`)
     - Demais teclas especiais → ignora com `pass`.

3. **Inicialização do script**
   - Chama `send_email()` para disparar o primeiro ciclo do temporizador e inicia o `keyboard.Listener(on_press=on_press)` com `listener.join()`.

---

## 3. Dependências e Cuidados

### Instalação das bibliotecas externas

```bash
pip install cryptography pynput
```

### Boas práticas no laboratório

- **Credenciais seguras:** nunca suba sua senha real ou *App Password* para repositórios públicos (mantenha valores fictícios como `'xxxx xxxx xxxx xxxx'` ou use variáveis de ambiente).
- **Escopo controlado:** execute os scripts de criptografia apenas com a pasta `test_files` populada com arquivos fictícios e preserve uma cópia do `encryption_key.key` caso precise restaurar os dados.

---

## 4. Boas Práticas de Defesa e Prevenção

Conhecer como ataques funcionam ajuda diretamente a entender como bloqueá-los. Abaixo estão medidas essenciais para evitar a infecção e reduzir o impacto caso algo suspeito seja executado:

### 4.1. Proteção contra Ransomware
- **Backups regulares (regra 3-2-1):** mantenha **3** cópias dos seus dados importantes, em **2** mídias diferentes, com **1** delas **fora do computador** (nuvem com histórico de versões ou HD externo desconectado). Se os arquivos locais forem criptografados, você consegue restaurá-los sem depender de resgate.
- **Princípio do menor privilégio:** use uma conta de usuário comum no dia a dia em vez de conta Administradora. Isso limita quais pastas e arquivos do sistema um script malicioso consegue alterar.
- **Acesso controlado a pastas e antivírus ativo:** recursos como o *Acesso a Pastas Controlado* (no Windows Defender) e soluções EDR/antivírus bloqueiam programas desconhecidos que tentam modificar ou sobrescrever vários arquivos em sequência.
- **Manter sistema e programas atualizados:** muitas infecções reais entram explorando falhas antigas já corrigidas em atualizações de segurança (*patches*).

### 4.2. Proteção contra Keyloggers
- **Monitoramento de processos e inicialização:** fique atento a scripts em segundo plano (como processos `pythonw.exe` ligados a arquivos `.pyw` desconhecidos) no Gerenciador de Tarefas e na lista de programas que iniciam com o sistema.
- **Firewall de saída:** ferramentas como `keylogger_mail.py` dependem de conexões externas (como a porta `587` SMTP) para enviar dados. Um firewall bem configurado alerta ou bloqueia programas não autorizados tentando acessar a internet.
- **Autenticação em dois fatores (MFA) e gerenciador de senhas:** mesmo que uma senha seja capturada por um keylogger, o MFA exige uma segunda confirmação (como aplicativo autenticador ou token físico), e o preenchimento automático do gerenciador de senhas evita que você digite as senhas tecla por tecla.

### 4.3. Hábitos Gerais de Segurança
- **Desconfiar de anexos, links e scripts de origem desconhecida:** evitar executar arquivos `.exe`, `.bat`, `.ps1`, `.py` ou `.pyw` baixados da internet ou recebidos por e-mail sem verificar a fonte.
- **Ambientes isolados para testes (Sandbox / VM):** sempre testar códigos de terceiros ou arquivos suspeitos em máquinas virtuais isoladas, nunca na máquina principal.
