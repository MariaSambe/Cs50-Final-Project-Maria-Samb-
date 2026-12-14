# Dashboard Saúde & Finanças

#### Video Demo: https://youtu.be/jEm4cS-sbmA

> **Nota antes da submissão:** substituir o marcador acima pelo URL real do
> vídeo de demonstração, com no máximo três minutos. O vídeo deve começar por
> mostrar o título do projeto, o nome da autora, os usernames do GitHub e do
> edX, a cidade e o país, e a data da gravação.

## Description

O **Dashboard Saúde & Finanças** é o meu projeto final do CS50x, o curso
introdutório de ciência da computação da Universidade de Harvard. É uma
aplicação web escrita em Python com Flask e SQLite que junta, numa única
interface, dois tipos de informação que normalmente ficam separados: indicadores
básicos de saúde pessoal e um registo simples de finanças pessoais. A ideia
nasceu de uma necessidade prática. Muitas pessoas acompanham o peso, a atividade
física e o dinheiro em aplicações diferentes, ou não acompanham nenhum deles de
forma regular. Ao colocar estes indicadores lado a lado, a aplicação oferece uma
visão rápida do estado geral do utilizador e torna mais fácil perceber se os
hábitos do dia a dia estão a evoluir na direção pretendida.

A página principal é um dashboard com quatro cartões. O primeiro mostra o
Índice de Massa Corporal, calculado a partir do peso e da altura guardados no
perfil, juntamente com a respetiva classificação. O segundo mostra os passos
registados no dia atual, a meta diária e uma barra de progresso com a
percentagem alcançada. O terceiro resume as finanças, apresentando o saldo e os
totais de receitas e despesas. O quarto cartão reúne um pequeno resumo de
saúde, atividade e finanças. Abaixo dos cartões existe uma tabela com as cinco
transações mais recentes, ordenadas da mais recente para a mais antiga, para que
o utilizador consiga confirmar rapidamente os últimos movimentos registados.

A página **Saúde** deixou de ser apenas uma calculadora isolada e passou a ser o
local onde os dados de saúde são efetivamente guardados. Nela, o utilizador pode
atualizar o nome, o peso, a altura e a meta diária de passos. Também pode
registar os passos de uma data específica. Se já existir um registo para essa
data, o valor é atualizado em vez de criar uma duplicação, porque faz sentido
existir apenas um total de passos por dia. A página mostra ainda os sete
registos mais recentes e mantém a tabela de referência das categorias de IMC.
Quando o perfil é alterado, o dashboard passa a usar os novos valores no
cálculo do IMC; quando os passos de hoje são alterados, a barra de progresso é
recalculada a partir da base de dados.

A página **Finanças** permite registar receitas e despesas com data, descrição,
valor e tipo. Os valores são guardados como números positivos e o tipo da
transação determina se entram no total de receitas ou no total de despesas.
Esta decisão evita ambiguidades com sinais negativos introduzidos pelo
utilizador e torna as consultas SQL mais simples e legíveis. Depois de guardar
uma transação, a página mostra uma mensagem de confirmação, o saldo atualizado e
as transações mais recentes. O dashboard usa exatamente os mesmos dados, por
isso não existem dois conjuntos de números para manter sincronizados. A página
mantém também as ferramentas educativas que já faziam parte do projeto original:
uma calculadora simples de orçamento, uma explicação da regra 50/30/20, um
simulador dessa regra e algumas dicas de poupança.

Todos os formulários principais usam pedidos `POST` e validação no servidor. O
nome e as descrições têm limites de tamanho; o peso, a altura, a meta de passos,
os passos diários e os valores monetários têm intervalos razoáveis; as datas têm
de ser válidas e não podem estar no futuro; e o tipo de transação só pode ser
`receita` ou `despesa`. Quando um valor é inválido, nada é guardado e o
utilizador recebe uma mensagem de erro. Quando o registo é válido, recebe uma
mensagem de sucesso. Esta validação é importante porque a validação apenas no
browser pode ser contornada e porque dados impossíveis, como uma altura igual a
zero ou uma despesa negativa, produziriam resultados errados ou confusos.

Na primeira execução, se a base de dados estiver vazia, a aplicação cria um
perfil e alguns registos iniciais de demonstração. Estes dados estão claramente
identificados com a palavra “demonstração”, tanto no nome do perfil como nas
descrições das transações, e o dashboard apresenta um aviso a explicar que são
dados iniciais. Isto permite demonstrar imediatamente todas as funcionalidades
no vídeo e nos testes, sem fingir que aqueles valores pertencem ao utilizador.
Se já existir um perfil, a aplicação não volta a inserir os dados de
demonstração nem substitui os dados existentes. O utilizador pode começar por
atualizar o perfil na página Saúde e depois acrescentar os seus próprios passos
e transações.

## Ficheiros do projeto

- `app.py` contém a aplicação Flask, a configuração, a criação das tabelas
  SQLite, as funções de cálculo e classificação do IMC, a validação dos
  formulários e as rotas `/`, `/dashboard`, `/saude`, `/financas` e `/sobre`.
- `templates/dashboard.html` apresenta os cartões principais, o aviso de dados
  de demonstração, as mensagens de confirmação ou erro e a tabela das últimas
  transações.
- `templates/saude.html` contém os formulários de perfil e de passos, o
  histórico recente e a tabela de categorias de IMC.
- `templates/financas.html` contém o formulário de transações, as últimas
  transações, a calculadora de orçamento, a regra 50/30/20 e as dicas de
  poupança.
- `templates/sobre.html` explica o objetivo do projeto, a motivação, as
  tecnologias utilizadas e os conceitos do CS50 aplicados.
- `static/style.css` contém o design visual original do projeto, incluindo a
  navegação, os cartões, a barra de progresso, as tabelas, os formulários, as
  mensagens e a adaptação a ecrãs mais pequenos.
- `requirements.txt` indica as dependências Python necessárias, nomeadamente
  Flask e Werkzeug.
- `test_app.py` contém testes automatizados com `unittest`, usando uma base de
  dados SQLite temporária para não alterar dados reais durante os testes.
- `.gitignore` impede que a base de dados local e outros artefactos gerados
  sejam incluídos acidentalmente na submissão.
- `README.md` é este ficheiro de documentação.

## Decisões de design

Escolhi Flask porque é uma framework leve e adequada a uma aplicação desta
dimensão. Ela permite separar claramente as rotas, os templates e a lógica de
acesso aos dados, sem a complexidade de uma framework maior. Escolhi SQLite
porque não exige um servidor de base de dados separado, guarda os dados num
único ficheiro e é suficiente para um projeto pessoal com um utilizador. O
caminho da base de dados é calculado a partir da localização de `app.py`, para
que a aplicação funcione independentemente da pasta a partir da qual é
arrancada. Para os testes, a aplicação pode receber um caminho alternativo e
usar uma base de dados temporária.

O projeto foi deliberadamente mantido como uma aplicação de um só perfil, sem
registo de contas nem início de sessão. Essa foi uma decisão de âmbito: o
objetivo era terminar um dashboard funcional e compreensível, não construir uma
plataforma multiutilizador. Por segurança básica, a chave secreta do Flask é lida
da variável de ambiente `SECRET_KEY`, com um valor de desenvolvimento apenas
como alternativa local, e o modo de debug só é ativado quando a variável
`FLASK_DEBUG` o pede explicitamente. A aplicação também arranca por omissão em
`127.0.0.1`, em vez de ficar exposta em todas as interfaces de rede.

O design visual original foi preservado: fundo em gradiente roxo e azul, cartões
brancos com cantos arredondados, navegação simples e páginas separadas para
dashboard, saúde, finanças e informação sobre o projeto. As alterações visuais
foram limitadas ao necessário para mostrar mensagens, formulários funcionais,
históricos e o aviso de dados de demonstração. Isto mantém a identidade do
projeto e evita transformar a fase de conclusão numa reconstrução completa.

## Como executar

É necessário ter Python 3 instalado. A partir da pasta `PS10_Final`, criar e
ativar um ambiente virtual, instalar as dependências e arrancar a aplicação:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Depois, abrir `http://127.0.0.1:5000` no browser. Na primeira execução será
criado o ficheiro local `dashboard.db`, junto de `app.py`, com dados de
demonstração claramente identificados. Esse ficheiro não deve ser submetido.

Para executar os testes automatizados:

```bash
python -m unittest -v test_app.py
```

Os testes verificam o cálculo e os limites de classificação do IMC, a criação
única dos dados de demonstração, a gravação do perfil e dos passos, a atualização
de passos da mesma data sem duplicação, o efeito de receitas e despesas no
saldo, a rejeição de dados inválidos e o carregamento das páginas principais.

## Limitações e melhorias futuras

A aplicação tem limitações assumidas. Só suporta um perfil e não tem
autenticação, por isso não deve ser usada para guardar dados sensíveis de várias
pessoas nem publicada na internet sem trabalho adicional de segurança. O IMC é
apenas um indicador geral e não substitui aconselhamento médico. As finanças são
um registo simples, sem categorias detalhadas, orçamentos mensais, edição ou
eliminação de transações, gráficos ou exportação. Também não existe integração
com relógios, telemóveis ou aplicações de fitness; os passos são introduzidos
manualmente. Melhorias futuras possíveis seriam contas de utilizador, gráficos
de evolução, categorias financeiras, exportação de relatórios e sincronização
com serviços de saúde, mas essas funcionalidades ficaram fora do âmbito para
manter o projeto final focado e terminável.

## Citação de assistência de IA

A ideia do projeto, a estrutura inicial das páginas e o design visual são meus.
Na fase de conclusão, usei assistência de IA (Muse) como ferramenta de apoio
para rever e completar a implementação: ligar realmente o SQLite ao dashboard,
criar formulários `POST` validados, melhorar a configuração de segurança básica,
acrescentar testes automatizados e ajudar a estruturar este README. Essa
assistência também está citada nos comentários das partes alteradas do código,
em conformidade com a política do projeto final do CS50. Antes de submeter,
devo rever o código, executar a aplicação e os testes, e ser capaz de explicar
o funcionamento do projeto com as minhas próprias palavras.
