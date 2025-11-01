
De modo que a anonimização de dados funcione de forma satisfatória e sem erros é preciso fazê-la de forma que 
execute os notebooks na seguinte ordem:

- 1: `empresa.ipynb` anonimiza as empresas e gera a tabela `empresa anonimizada`
- 2: `telefone.ipynb` anonimiza os telefones das empresas, utilizando a tabela gerada anteriormente, 
  `empresa_anonimizada`
- 3: `empregado.ipynb` anonimiza os dados dos empregados, vinculando cada um à sua empresa