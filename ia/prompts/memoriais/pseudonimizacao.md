# MEMORIAL DESCRITIVO – DOCUMENTAÇÃO DA PSEUDONIMIZAÇÃO UTILIZADA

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
   ## a. Função `embaralhar()` - Pseudonimização por embaralhamento
    1) Descrição do método: Função que realiza pseudonimização através da seleção e embaralhamento de letras de strings.
    2) Finalidade: Pseudonimizar dados como nomes de cidades e bairros, mantendo certa relação com o original mas impossibilitando identificação direta
    3) Algoritmo implementado:
        ``` python
        from random import sample, shuffle
        def embaralhar(nome):
            if len(nome) < 3:
                return nome
                
            letras = sample(list(nome.replace(' ', '')), 3)
            shuffle(letras)
                
            return ''.join(letras)
    4) Parâmetros de entrada
        - `nome`: String contendo o texto a ser pseudonimizado
    5) Processamento:
        - Remove espaços em branco do texto
        - Verifica se o texto possui pelo menos 3 caracteres
        - Seleciona 3 letras aleatórias do texto
        - Embaralha a ordem das letras selecionadas
        - Retorna a combinação das 3 letras embaralhadas
    6) Saída
        - String de 3 caracteres contendo letras aleatórias do texto original em ordem embaralhada
    7) Aplicação
        - Utilizada para pseudonimizar campos `cidade` e `bairro` nas tabelas `empresa` e `empregado`

    --- 
   ## b. Função de hash SHA-256 - Pseudonimização criptográfica

    1) Descrição do método: Implementação irreversível utilizando função hash criptográfica SHA-256
    2) Finalidade: Proteger dados sensíveis como CPF e e-mail através da transformação criptográfica SHA-256
    3) Algoritmo implementado:
        ``` python
        from hashlib import sha256
        lambda x: sha256(str(x).encode().hexdigest())
    4) Parâmetros de entrada
        - Dados sensíveis em formato de string (CPF, e-mail, senha)
    5) Processamento:
        - Converte o dado para string
        - Codifica para bytes
        - Aplica função hash SHA-256
        - Converte resultado para representação hexadecimal
    6) Saída
        - String hexadecimal de 64 caracteres representando o hash SHA-256
    7) Características de Segurança:
        - Irreversibilidade: Impossível de obter dado original a partir do hash
        - Determinismo: Mesmo dado sempre gera o mesmo hash
        - Resistência a colisões: Dificuldade extrema de encontrar dois dados com o mesmo hash
    8) Aplicação
        - Utilizada para pseudonimizar campos `cpf`, `email` e `senha`
6) **Justificativa das Escolhas**
    1) Pseudonimização vs Anonimização
        - Pseudonimização: Aplicada quando é necessário manter referência cruzada controlada
        - Aplicada quando a informação original pode ser completamente descartada
    2) Nível de proteção
        - Alta proteção: Hash SHA-256 para dados críticos
    3) Conformidade com LGPD
        - Todos os métodos implementados atendem aos princípios de segurança pela Lei Geral de Proteção de Dados, garantindo tratamento adequado das informações pessoais 