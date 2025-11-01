# Fazendo importações
from hashlib import sha256
from random import sample, shuffle, choice, randint

# Pega três letras aleatórias do nome
def embaralhar(nome):
    if len(nome) < 3:
        return shuffle(nome)
    
    letras = sample(list(nome.replace(' ', '')), 3)
    shuffle(letras)
    
    return ''.join(letras) # Transforma lista em string

# Gerando ruas
def gerar_rua():
    letra = choice('ABCDEFGHIJKLMONPQRSTUVWXYZ')
    numero = randint(1, 99)
    
    return f'Rua {letra}{numero}'

# Generalizando UF
def regionaliza(uf):
    match uf:
        case 'AC' | 'AM' | 'RR' | 'RO' | 'PA' | 'AP' | 'TO':
            return 'Região Norte'
        case 'MA' | 'PI' | 'BA' | 'CE' | 'RN' | 'PB' | 'PE' | 'AL' | 'SE':
            return 'Região Nordeste'
        case 'MT' | 'MS' | 'GO' | 'DF':
            return 'Região Centro-Oeste'
        case 'SP' | 'RJ' | 'MG' | 'ES':
            return 'Região Sudeste'
        case 'PR' | 'SC' | 'RS':
            return 'Região Sul'
    return 'Região Desconhecida'

# Anonimização de Telefone
def anonimiza_telefone(df_anonimizado):
    df_anonimizado['telefone'] = df_anonimizado['telefone'].apply (
        lambda x: f'{x[:4]} XXXXX-XXXX' # Captura somente DDD
    )

def anonimiza_telefone_empregado(df_anonimizado):
    df_anonimizado['telefone_empregado'] = df_anonimizado['telefone_empregado'].apply (
        lambda x: f'{x[:4]} XXXXX-XXXX' # Captura somente DDD
    )

# Anonimizando Email
def anonimiza_email(df_anonimizado):
    df_anonimizado['email'] = df_anonimizado['email'].apply (
        lambda x: sha256(str(x).encode()).hexdigest() # Converte para SHA-256
    )

# Generalização de CEP
def generaliza_cep(df_anonimizado):
    # Captura somente três primeiros caracteres (região, sub-região e setor)
    df_anonimizado['cep'] = df_anonimizado['cep'].str[:3]

# Generalização de UF
def generaliza_uf(df_anonimizado):
    df_anonimizado['regiao'] = df_anonimizado['regiao'].apply (
        lambda x: regionaliza(str(x))
    )

# Pseudonimizando cidades
def pseudonimiza_cidade(df_anonimizado):
    df_anonimizado['cidade'] = df_anonimizado['cidade'].apply (
        lambda x: embaralhar(x.upper())
    )

# Pseudonimizando bairros
def pseudonimiza_bairro(df_anonimizado):
    df_anonimizado['bairro'] = df_anonimizado['bairro'].apply (
        lambda x: embaralhar(x.upper())
    )

# Anonimização de Ruas
def anonimiza_rua(df_anonimizado):
    df_anonimizado['rua'] = df_anonimizado['rua'].apply (
        lambda x: gerar_rua()
    )

# Anonimização de Números
def anonimiza_numero(df_anonimizado):
    df_anonimizado['numero'] = df_anonimizado['numero'].apply (
        lambda x: randint(1, 999)
    )

def processa_endereco(df_anonimizado):
    generaliza_cep(df_anonimizado)
    generaliza_uf(df_anonimizado)
    pseudonimiza_cidade(df_anonimizado)
    pseudonimiza_bairro(df_anonimizado)
    anonimiza_rua(df_anonimizado)
    anonimiza_numero(df_anonimizado)

def processa_empregado(df_anonimizado):
    anonimiza_email(df_anonimizado)
    anonimiza_telefone_empregado(df_anonimizado)