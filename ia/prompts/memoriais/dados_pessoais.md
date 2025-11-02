# MEMORIAL DESCRITIVO – PROTEÇÃO DOS DADOS PESSOAIS DOS USUÁRIOS

1) **Nome da empresa:** Involucre

2) **Nome do aplicativo:** Involucre

3) **Nome completo dos integrantes do grupo da 1ª série:**
    - Achiles José Barcala Rodrigues Silva
    - Davi Aliaga Puleto Ramos Da Silva
    - Enzo De Albuquerque Anegue
    - Isabella Gimenes Dos Santos
    - João Pedro de Sousa Capelli
    - João Vitor Maldonado Ianoni
    - Noé Rodrigo Carrion Cusiquispe

4) **Classe do grupo:** 1J
5) **Informações da proteção de dados pessoais:**
   ## a. Tabela de Empresas (no banco de dados anonimizado como `empresa_anonimizada`)
    1)  **Nome do Campo:** `id`
        - **Descrição:** Identificador único e intransferível da empresa no banco de dados
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Mantido como chave primária para relacionamento entre tabelas
    2)  **Nome do Campo:** `nome`
        - **Descrição:** Nome fantasia ou razão social da empresa
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização - substituído por "empresa_XXX" onde XXX é o ID formatado com zeros à esquerda
    3) **Nome do Campo:** `email`
        - **Descrição:** Endereço de e-mail do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização por hash criptográfico (SHA-256).
    4) **Nome do Campo:** `senha`
        - **Descrição:** Senha vinculada a conta do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização por hash criptográfico (SHA-256).
    5) **Nome do Campo:** `cnpj`
        - **Descrição:** Cadastro Nacional da Pessoa Jurídica
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização por generalização - mantida apenas a raiz do CNPJ (8 primeiros dígitos), removendo filial e dígitos verificadores
    6)  **Nome do Campo:** `cep`
        - **Descrição:** Código de Endereçamento Postal da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - mantido apenas os três primeiros dígitos (região, sub-região e setor)
    7)  **Nome do Campo:** `uf` (no banco de dados anonimizado como `regiao`)
        - **Descrição:** Unidade Federativa da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização por generalização - UF convertida para regiões (Norte, Nordeste, Centro-Oeste, Sudeste e Sul)
    8)  **Nome do Campo:** `cidade`
        - **Descrição:** Cidade da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização - três letras aleatórias do nome da cidade embaralhadas
    9)  **Nome do Campo:** `bairro`
        - **Descrição:** Bairro da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização - três letras aleatórias do nome do bairro embaralhadas
    10)  **Nome do Campo:** `rua`
        - **Descrição:** Logradouro da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - substituída por "Rua LNN" onde L é uma letra aleatória e NN são números aleatórios entre 1-99
    11)  **Nome do Campo:** `numero`
        - **Descrição:** Número da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - substituída por número aleatório entre 1-999
    12)  **Nome do Campo:** `cod_plano` (no banco de dados anonimizado como `plano`)
         - **Descrição:** Plano de serviço contratado pela empresa
         - **Classe da informação:** Dado não sensível
         - **Medida de proteção adotada:** Sem necessidade de proteção específica - mantido o nome original do plano
    ---

   ## b. Tabela de Empregados (no banco de dados anonimizado como `empregado_anonimizado`)
    1)  **Nome do Campo:** `id`
        - **Descrição:** Identidicador único e intransferível do empregado no banco de dados
        - **Classe da informação:** Dado pessoal indentificável
        - **Medida de proteção adotada:** Mantido original (sem necessidade de proteção)
    2)  **Nome do Campo:** `nome`
        - **Descrição:** Nome do empregado
        - **Classe da informação:** Dado identificável
        - **Medida de proteção adotada:** Pseudonimização - substituído por "empregado_XXXX" onde XXXX é o ID com zeros à esquerda.
    3)  **Nome do Campo:** `sobrenome`
        - **Descrição:** Sobrenome do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Exclusão completa do banco de dados anonimizado.
    4)  **Nome do Campo:** `cpf`
        - **Descrição:** Cadastro de Pessoa Física do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização por hash criptográfico (SHA-256).
    5)  **Nome do Campo:** `email`
        - **Descrição:** Endereço de e-mail do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização por hash criptográfico (SHA-256).
    6)  **Nome do Campo:** `senha`
        - **Descrição:** Senha vinculada a conta do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização por hash criptográfico (SHA-256).
    7)  **Nome do Campo:** `telefone_empregado`
        - **Descrição:** Número de telefone do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - mantendo apenas o DDD e substituindo o restante por XXXXX-XXXX
    8) **Nome do Campo:** `cargo`
        - **Descrição:** Cargo/função do empregado na empresa
        - **Classe da informação:** Dado não sensível
        - **Medida de proteção adotada:** Sem necessidade de proteção específica - mantido o valor original por não constituir informação sensível ou identificável
    9) **Nome do Campo:** `tipo`
        - **Descrição:** Categoria do empregado no sistema (OPERÁRIO ou GESTOR)
        - **Classe da informação:** Dado não sensível
        - **Medida de proteção adotada:** Sem necessidade de proteção específica - mantido o valor original por representar apenas a categoria funcional sem dados pessoais sensíveis
    10) **Nome do Campo:** `cep`
        - **Descrição:** Código de Endereçamento Postal da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - mantido apenas os três primeiros dígitos (região, sub-região e setor)
    11) **Nome do Campo:** `uf` (no banco de dados anonimizado como `regiao`)
        - **Descrição:** Unidade Federativa da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização por generalização - UF convertida para regiões (Norte, Nordeste, Centro-Oeste, Sudeste e Sul)
    12) **Nome do Campo:** `cidade`
        - **Descrição:** Cidade da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização - três letras aleatórias do nome da cidade embaralhadas
    13)   **Nome do Campo:** `bairro`
          - **Descrição:** Bairro da residência do empregado
          - **Classe da informação:** Dado pessoal identificável
          - **Medida de proteção adotada:** Pseudonimização - três letras aleatórias do nome do bairro embaralhadas
    14) **Nome do Campo:** `rua`
        - **Descrição:** Logradouro da residência do empregado
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - substituída por "Rua LNN" onde L é uma letra aleatória e NN são números aleatórios entre 1-99
    15)   **Nome do Campo:** `numero`
          - **Descrição:** Número da residência do empregado
          - **Classe da informação:** Dado pessoal identificável
          - **Medida de proteção adotada:** Anonimização simples - substituída por número aleatório entre 1-999
    16)    **Nome do Campo:** `cod_empresa` (no banco de dados anonimizado como `empresa`)
           - **Descrição:** Empresa onde o empregado trabalha
           - **Classe da informação:** Dado pessoal identificável
           - **Medida de proteção adotada:** Pseudonimização - substituído pelo nome anonimizado da empresa a partir da tabela `empresa_anonimizada`
    ---

   ## c. Tabela de Telefones das Empresas (no banco de dados anonimizado como `telefone_anonimizado_empresa`)
    1)  **Nome do Campo:** `id`
        - **Descrição:** Identificador único e intransferível do telefone no banco de dados
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Mantido como chave primária para relacionamento entre tabelas
    2)  **Nome do Campo:** `telefone`
        - **Descrição:** Número de telefone da empresa
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Anonimização simples - mantido apenas o DDD, substituindo o restante por "XXXXX-XXXX"
    3) **Nome do Campo:** `cod_empresa` (no banco de dados anonimizado como `empresa`)
        - **Descrição:** Empresa onde o telefone pertence
        - **Classe da informação:** Dado pessoal identificável
        - **Medida de proteção adotada:** Pseudonimização - substituído pelo nome anonimizado da empresa a partir da tabela `empresa_anonimizada` 