1	Listar sem registros.
200 e array vazio.

2	Cadastrar dois chamados diferentes.
201 em ambos, com IDs distintos e status inicial aberto.

3	Listar os chamados.
Os dois registros cadastrados.

4	Consultar cada chamado pelo ID.
200 e os dados correspondentes.

5	Atualizar o primeiro chamado.
200, mesmo ID e campos atualizados.

6	Consultar os dois chamados novamente.
Primeiro atualizado e segundo preservado.

7	Excluir o primeiro chamado.
204, sem corpo.

8	Consultar o chamado excluído.
404 e mensagem JSON informando que não foi encontrado.

9	Listar novamente. 
Apenas o segundo chamado.

10	Atualizar e excluir um ID inexistente.
404 em ambas as operações, sem alterar os registros existentes.
