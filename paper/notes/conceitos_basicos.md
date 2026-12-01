# Conceitos básicos para entender o artigo

Guia de leitura. Cada conceito segue a mesma ordem:

- **Exemplo simples:** uma situação do dia a dia.
- **Explicação:** o que o conceito é.
- **No nosso estudo:** o número real do artigo.
- **Comparando:** o que o exemplo simples e o nosso resultado têm em comum.

Os números do estudo vêm de `paper/numbers.tex` e da Tabela 1. Onde eu fiz uma conta
aproximada a partir deles, está escrito "conta aproximada".

## 1. O estudo em três frases

Damos a mesma tarefa de programação a um modelo de duas formas: com o código do repositório
em texto, e com esse mesmo código em imagem. Rodamos os testes do benchmark na resposta e
vemos se passa. A pergunta é quanto o modelo piora quando o código vem em imagem.

Tamanho do estudo: 5 modelos abertos, 981 itens (135 do CoderUJB, em 13 projetos, e 846 do
DevEval, em 79 repositórios), 4 condições por item.

## 2. Vocabulário do experimento

| Termo | O que é |
|---|---|
| VLM | Modelo que lê texto e imagem. |
| Token | Pedaço de texto ou de imagem que o modelo processa. Menos tokens, menos custo. |
| Renderizar | Transformar o código em imagem, como uma captura de tela. |
| Benchmark | Conjunto de tarefas com correção automática. Usamos CoderUJB (Java) e DevEval (Python). |
| Item | Uma tarefa do benchmark: completar uma função ou um método. |
| Condição | A forma do contexto: texto, ou imagem com fonte de 10, 12 ou 14 px. |
| Execução | Uma resposta do modelo. Como ele sorteia palavras, cada execução pode dar outra resposta. |
| Célula | Um trio (modelo, item, condição). Cada célula tem 2 ou 3 execuções. |
| Taxa de aprovação | Fração das respostas que passam em todos os testes. |
| Gap | Taxa em imagem menos taxa em texto. Negativo quer dizer que a imagem piora. |
| Razão de tokens | Tokens com imagem divididos por tokens com texto. |

### Pontos percentuais (pp) não são porcentagem

- **Exemplo simples:** um aluno tirava 60% de acertos e passou a tirar 30%. Ele caiu
  30 pontos percentuais. Em termos relativos, perdeu metade (50%) do que acertava.
- **Explicação:** pp é a subtração direta entre duas taxas. Porcentagem relativa é a
  divisão. São números diferentes, e misturar os dois confunde.
- **No nosso estudo:** o Gemma 4 no CoderUJB passa em 44,8% em texto e tem gap de
  -36,5 pp. Em imagem ele fica em cerca de 8% (conta aproximada: 44,8 menos 36,5).
- **Comparando:** como o aluno, o Gemma caiu 36,5 pontos, o que é mais de três quartos
  do que ele acertava. O artigo sempre fala em pp.

### Razão de tokens

- **Exemplo simples:** uma corrida de táxi custava 100 reais e passou a custar 18. A
  razão é 0,18.
- **Explicação:** razão abaixo de 1 quer dizer que a imagem custa menos tokens que o texto.
- **No nosso estudo:** vai de 0,18 (Gemma) a 0,70 (Mistral).
- **Comparando:** o Gemma paga 18% do preço em tokens, mas é também um dos que mais
  perdem acerto. Essa troca entre custo e acerto é o assunto do artigo.

## 3. Incerteza: por que todo número vem com um intervalo

### Erro-padrão e intervalo de confiança

- **Exemplo simples:** uma pesquisa eleitoral diz "40% dos votos, margem de erro de 2
  pontos". Ela ouviu uma amostra, não todos os eleitores. O valor real deve estar entre
  38% e 42%.
- **Explicação:** o **erro-padrão (EP)** mede quanto a estimativa balançaria com outra
  amostra. O **intervalo de confiança de 95% (IC 95%)** é a estimativa mais ou menos cerca
  de 2 erros-padrão. É a "margem de erro" da pesquisa.
- **No nosso estudo:** a média dos cinco modelos no CoderUJB é -28,3 pp, com IC 95% de
  -33,4 a -22,1. No DevEval é -26,1 pp, de -29,9 a -22,1.
- **Comparando:** como na pesquisa, medimos uma amostra de itens. O valor real da perda
  deve estar dentro da faixa. O ponto principal: a faixa inteira fica **abaixo de zero**,
  então a perda não é acaso da amostra.

### Amostra maior, intervalo mais estreito

- **Exemplo simples:** uma pesquisa com 200 pessoas tem margem maior que uma com 2000.
- **Explicação:** mais dados, menos incerteza.
- **No nosso estudo:** o Qwen3.5 27B tem IC de -41,0 a -22,8 no CoderUJB (135 itens,
  13 projetos) e de -32,3 a -24,1 no DevEval (846 itens, 79 repositórios).
- **Comparando:** o intervalo do CoderUJB tem 18 pp de largura e o do DevEval tem 8 pp.
  O CoderUJB é a "pesquisa pequena": responde à pergunta principal, mas com menos precisão.

## 4. Como o intervalo é calculado

### Pareado

- **Exemplo simples:** para saber se uma dieta funciona, pesar as mesmas 20 pessoas antes
  e depois é melhor do que comparar 20 pessoas que fizeram a dieta com outras 20 que não
  fizeram. Cada pessoa é comparada com ela mesma.
- **Explicação:** no desenho pareado, a diferença entre as pessoas (uma pesa 60 kg, outra
  100 kg) sai da conta. Sobra só o efeito da dieta.
- **No nosso estudo:** cada item é respondido em texto e em imagem, pelo mesmo modelo. O
  gap é a média das diferenças item a item.
- **Comparando:** o item é a pessoa, e a condição é o "antes e depois". Alguns itens são
  muito mais difíceis que outros, e o pareamento tira essa diferença da conta.

### Agrupado (por projeto ou repositório)

- **Exemplo simples:** para saber a altura média dos brasileiros, medir 100 pessoas de 5
  famílias vale menos que medir 100 pessoas sem parentesco. Parentes se parecem. Na
  prática você tem perto de 5 informações, não 100.
- **Explicação:** quando os dados vêm em grupos parecidos, a unidade que conta é o grupo.
  O intervalo agrupado é mais largo e mais honesto.
- **No nosso estudo:** os 135 itens do CoderUJB vêm de 13 projetos, e os 846 do DevEval
  de 79 repositórios. Itens do mesmo projeto usam o mesmo estilo e as mesmas bibliotecas.
- **Comparando:** o projeto é a família. O artigo trata o CoderUJB como 13 unidades, não
  135, e por isso seus intervalos são largos.

### Bootstrap

- **Exemplo simples:** você tem uma sacola com 13 bolas numeradas. Sorteia 13 vezes,
  devolvendo a bola a cada vez, e calcula a média. Repete isso 2000 vezes. As 2000 médias
  mostram quanto a média pode variar.
- **Explicação:** bootstrap é calcular a incerteza por simulação, sorteando de novo os
  próprios dados com reposição.
- **No nosso estudo:** sorteamos os projetos (ou repositórios) 2000 vezes para o intervalo
  da média dos cinco modelos: -33,4 a -22,1 no CoderUJB.
- **Comparando:** as bolas são os 13 projetos. O intervalo vai do valor que deixa 2,5% das
  2000 médias abaixo até o que deixa 2,5% acima.

## 5. Testes estatísticos, passo a passo

### 5.1 A ideia: um julgamento

- **Exemplo simples:** num tribunal, o réu é inocente até prova em contrário. Só é
  condenado se a evidência for forte. Se a evidência é fraca, ele sai livre, o que não
  prova que é inocente.
- **Explicação:** o teste começa supondo que **não há efeito** (a **hipótese nula**).
  Só abandonamos essa suposição se os dados forem muito improváveis sob ela. Aí dizemos
  que o resultado é **estatisticamente significativo**.
- **No nosso estudo:** a hipótese nula é "texto e imagem dão a mesma taxa de aprovação",
  isto é, gap igual a zero.
- **Comparando:** o "réu" é a hipótese de que a imagem não atrapalha. A evidência contra
  ela foi forte nos 10 julgamentos (5 modelos, 2 benchmarks).

### 5.2 O valor-p

- **Exemplo simples:** você desconfia que uma moeda é viciada. Joga 10 vezes e saem 9
  caras. Com uma moeda honesta, um resultado tão desequilibrado (9 ou 10 de um mesmo lado)
  acontece em 22 das 1024 sequências possíveis, cerca de 0,02. Esse 0,02 é o valor-p.
  Com 6 caras em 10, o p seria cerca de 0,75, e não concluiríamos nada.
- **Explicação:** o valor-p é a chance de ver dados tão extremos quanto os nossos,
  **supondo que não há efeito**. O limite usual é 0,05: abaixo disso, rejeitamos a
  hipótese nula. Não é a chance de a hipótese ser verdadeira, e não mede o tamanho do
  efeito.
- **No nosso estudo:** o maior dos 10 valores-p (já corrigidos, ver 5.5) é 0,0050, no
  CoderUJB. No DevEval o maior é 9,8 x 10^-13, um número com 12 zeros depois da vírgula.
- **Comparando:** a moeda com 9 caras em 10 dá p de 0,02 e já convence. Nosso resultado
  mais fraco é 4 vezes mais improvável que isso sob "não há efeito". Os do DevEval
  equivalem a uma moeda dando cara dezenas de vezes seguidas.

### 5.3 O teste t: a quantos erros-padrão de zero?

- **Exemplo simples:** a balança da farmácia erra em mais ou menos 0,5 kg. Você se pesa
  antes e depois das férias e a diferença é 0,3 kg: está dentro do erro, pode não ser
  nada. Se a diferença é 5 kg, são 10 vezes o erro da balança: você engordou mesmo.
- **Explicação:** o teste t divide o efeito pelo erro-padrão. O resultado (a
  **estatística t**) diz a quantos erros-padrão de zero o efeito está. Abaixo de 2, pode
  ser acaso. Bem acima de 2, é efeito real. O IC 95% e o teste são a mesma conta: se o
  intervalo não contém zero, o p é menor que 0,05.
- **No nosso estudo:**
  - Gemma 4 no CoderUJB: gap de -36,5 pp, IC de -44,7 a -28,3. O erro-padrão é cerca de
    3,8 pp, então o gap está a quase 10 erros-padrão de zero (conta aproximada: metade
    da largura do intervalo dividida por 2,2).
  - Qwen2.5-VL no CoderUJB, o caso mais fraco: gap de -12,9 pp, IC de -21,1 a -4,7. O
    gap está a cerca de 3,4 erros-padrão de zero (mesma conta aproximada).
- **Comparando:** o Gemma é o caso dos 5 kg na balança: ninguém discute. O Qwen2.5-VL é
  uma diferença de 1,7 kg numa balança que erra 0,5: menor, mas ainda claramente acima
  do erro. É dele o p de 0,0050, o maior da família.

**Por que "dividido por 2,2" e não por 2?** O multiplicador depende de quantos grupos
independentes há (os **graus de liberdade**). Com muitos grupos é 1,96. Com os 13 projetos
do CoderUJB é cerca de 2,2: menos grupos, mais cautela.

### 5.3b A conta do valor-p do artigo, passo a passo

Os valores abaixo são os gravados em `results/analysis/gaps.json`, para o Qwen2.5-VL, o
modelo de resultado mais fraco nos dois benchmarks.

**Passo 1: uma diferença por item.** Para cada item, taxa em imagem (média dos três
tamanhos de fonte) menos taxa em texto. Um item que passa nas 2 execuções em texto e em
nenhuma em imagem dá -1. Um que empata dá 0.

**Passo 2: o gap é a média dessas diferenças.**

**Passo 3: o erro-padrão, contando projetos.** Somam-se as diferenças dentro de cada
projeto, e mede-se quanto esses totais variam de um projeto para outro. Se todos os
projetos puxam para o mesmo lado, o erro-padrão é pequeno.

**Passo 4: a estatística t.** É o gap dividido pelo erro-padrão.

**Passo 5: o valor-p.** Uma curva conhecida, a distribuição t, diz com que frequência um
t tão grande apareceria se o gap verdadeiro fosse zero. Ela depende dos graus de
liberdade, que aqui são o número de projetos menos 1. Olham-se as duas pontas da curva
(efeito para mais ou para menos), por isso o teste é "bilateral".

**Passo 6: a correção de Holm.** Os 10 valores-p (5 modelos, 2 benchmarks) são ordenados
do menor para o maior. O menor é multiplicado por 10, o seguinte por 9, e assim até o
maior, que é multiplicado por 1.

| Passo | CoderUJB | DevEval |
|---|---|---|
| Itens | 135 | 846 |
| Projetos ou repositórios | 13 | 79 |
| Gap (média das diferenças) | -12,88 pp | -16,52 pp |
| Erro-padrão agrupado | 3,76 pp | 1,85 pp |
| t = gap / erro-padrão | -3,43 | -8,91 |
| Graus de liberdade | 12 | 78 |
| Valor-p antes da correção | 0,00503 | 1,63 x 10^-13 |
| Posição entre os 10, do menor para o maior | 10a (o maior) | 5a |
| Multiplicador de Holm | 1 | 6 |
| p de Holm | 0,0050 | 9,8 x 10^-13 |

- **Como ler o CoderUJB:** o gap está a 3,43 erros-padrão de zero. Com 12 graus de
  liberdade, um t desse tamanho ou maior só aparece em 0,5% das vezes quando não há
  efeito. Como esse é o maior p da família, o Holm o multiplica por 1 e ele fica igual.
  É o "maior p de Holm" que o artigo cita.
- **Como ler o DevEval:** o gap está a 8,91 erros-padrão de zero, e há 79 repositórios.
  A chance disso sem efeito é de 1,63 x 10^-13. Ele é o quinto menor dos 10, então é
  multiplicado por 6 e vira 9,8 x 10^-13.
- **Comparando com a moeda:** na moeda, contamos as sequências tão extremas quanto 9
  caras e dividimos pelo total. Aqui a curva t faz o mesmo papel: ela dá a fração dos
  resultados possíveis, sob "não há efeito", que ficariam tão longe de zero quanto o
  nosso. Ninguém faz essa conta à mão; o código chama uma função pronta (`scipy.stats.t`)
  em `src/codeimg/analysis/stats.py`, na função `cluster_t`.

**Por que o p do DevEval é tão menor, se os gaps são parecidos?** Por dois motivos. O
erro-padrão é a metade (1,85 contra 3,76), porque há seis vezes mais itens e
repositórios. E com 79 repositórios a curva t é mais estreita do que com 13, então o
mesmo t vale mais.

**Quanto custa agrupar por projeto.** O mesmo arquivo traz a conta sem agrupar, tratando
os 135 itens do CoderUJB como independentes: erro-padrão de 2,64 pp e p de 3,06 x 10^-6.
Agrupando por projeto, o erro-padrão sobe para 3,76 e o p para 0,005. O artigo usa o
agrupado, que é o mais cauteloso, e mostra o outro na Tabela A4.

### 5.4 Os dois erros possíveis

- **Exemplo simples:** um alarme de incêndio pode errar de dois jeitos. Tocar sem fogo
  (alarme falso) ou ficar calado com fogo (falha). Um alarme muito sensível toca à toa;
  um pouco sensível deixa passar incêndio.
- **Explicação:** o **falso positivo** é declarar um efeito que não existe; o limite de
  0,05 controla isso. O **falso negativo** é não ver um efeito que existe; ele é comum
  quando há poucos dados. A capacidade de ver um efeito real se chama **poder**.
  Consequência: "não significativo" quer dizer "não deu para ver", e não "não existe".
- **No nosso estudo:** a comparação fora da amostra no CoderUJB deu 5,2 com erro-padrão
  de 4,8 (ver 5.7). Isso é cerca de 1 erro-padrão de zero: não significativo.
- **Comparando:** é o alarme calado. Com 135 itens e 13 projetos, o CoderUJB é um alarme
  pouco sensível. O artigo diz "apoio mais fraco no CoderUJB", e não "o efeito não existe
  no CoderUJB".

### 5.5 Muitos testes de uma vez: Holm e BH

- **Exemplo simples:** um bilhete de loteria tem pouca chance. Quem compra 20 bilhetes
  tem boa chance de ganhar algum prêmio. Com testes é igual: 1 teste sem efeito real tem
  5% de chance de alarme falso; 20 testes têm 64% de chance de **pelo menos um**.
- **Explicação:** quem faz muitos testes precisa exigir mais de cada um. Um grupo de
  testes corrigidos juntos se chama **família**. O artigo usa dois métodos.

**Os dois métodos no mesmo exemplo.** Quatro testes com valores-p 0,001, 0,012, 0,030 e
0,040. Sem correção, os quatro passam.

- **Holm (rigoroso):** garante no máximo 5% de chance de qualquer alarme falso na
  família. Compara o menor p com 0,05 / 4 = 0,0125 (passa), o seguinte com 0,05 / 3 =
  0,0167 (0,012 passa), o seguinte com 0,05 / 2 = 0,025 (0,030 não passa, e para aí).
  Resultado: 2 de 4.
- **BH (mais leve):** aceita que cerca de 5% dos achados sejam falsos. O limite de cada p
  é sua posição dividida pelo total, vezes 0,05: 0,0125, 0,025, 0,0375 e 0,05. O último p
  abaixo do seu limite é o quarto (0,040 contra 0,05), então todos passam. Resultado: 4 de 4.

**No nosso estudo, três famílias:**

| Família | Quantos testes | Método | Resultado |
|---|---|---|---|
| Os gaps principais | 10 | Holm | Os 10 passam. Maior p de Holm: 0,0050. |
| Comparações entre tamanhos de fonte | várias por modelo e benchmark | BH | 4 pares passam. Maior p de BH entre eles: 0,0015. |
| Item por item, no CoderUJB | 540 | BH | 1 chamava atenção antes da correção. Depois: 0. |
| Item por item, no DevEval | 3384 | BH | 38 chamavam atenção antes da correção. Depois: 0. |

- **Comparando:** os 10 gaps são poucos bilhetes, todos premiados com folga, e o método
  rigoroso (Holm) não derruba nenhum. Os 3384 testes por item são milhares de bilhetes:
  38 "prêmios" entre 3384 é cerca de 1% dos testes, e um punhado assim aparece mesmo sem
  efeito real. A correção derruba todos. Por
  isso o artigo diz que a perda varia entre itens, mas que não sabemos apontar quais.

**"p de Holm" e "p de BH"** são valores-p já corrigidos (aumentados), prontos para comparar
com 0,05.

### 5.6 Teste de Wald: "esses números são todos iguais?"

- **Exemplo simples:** cinco turmas fizeram a mesma prova. As médias foram 6,9, 7,0, 7,0,
  7,1 e 7,0: diferença que cabe no acaso. Se fossem 4, 6, 7, 8 e 9, ninguém diria que as
  turmas são iguais. O teste de Wald faz essa pergunta de uma vez, sem comparar turma com
  turma.
- **Explicação:** o teste calcula um número chamado **qui-quadrado**, que mede o quanto
  os valores estão espalhados, descontada a incerteza de cada um. Os **graus de
  liberdade (gl)** são o número de diferenças livres: com 5 valores, são 4. Se os valores
  fossem iguais, o qui-quadrado ficaria perto de 4. Acima de 9,5, o p é menor que 0,05.
- **No nosso estudo:** a pergunta é se os cinco modelos perdem o mesmo tanto com a
  imagem. O qui-quadrado é 40,2 no CoderUJB (p de 4,0 x 10^-8) e 127,3 no DevEval (p de
  1,4 x 10^-26), com 4 gl.
- **Comparando:** o limite é 9,5, e tivemos 40 e 127. É o caso das turmas com médias de
  4 a 9: os modelos não perdem o mesmo tanto. Isso bate com a Tabela 1, onde a perda em
  logit vai de -2,37 (Qwen2.5-VL) a -5,71 (Gemma) no CoderUJB. O teste não diz qual modelo
  difere de qual, só que não são todos iguais.

### 5.7 Razão de verossimilhanças e teste fora da amostra

- **Exemplo simples:** você quer prever o tempo de entrega de uma pizzaria. Regra simples:
  "sempre 30 minutos". Regra complicada: "30 minutos, mais um ajuste para cada bairro". A
  regra complicada sempre acerta melhor as entregas que você já viu, porque tem mais
  liberdade. A pergunta é: ela acerta **tão** melhor que vale a complicação? E ela acerta
  melhor as entregas da semana que vem?
- **Explicação:**
  - A **verossimilhança** é uma nota de quão bem uma regra explica os dados. Maior é melhor.
  - O **teste da razão de verossimilhanças** pergunta se a regra complicada melhora mais
    do que melhoraria por acaso. p pequeno: o ajuste extra faz falta.
  - O teste **fora da amostra** é mais exigente: monta a regra sem uma parte dos dados e
    confere a previsão nessa parte. Regra que só decorou os dados vistos falha aqui.
- **No nosso estudo:** a regra simples é "a imagem tira o mesmo tanto de todo item". A
  complicada é "cada item perde um tanto próprio" (o termo item:condição).
  - Razão de verossimilhanças: 14,0 no CoderUJB (p de 8,9 x 10^-5) e 320,8 no DevEval
    (p de 5,0 x 10^-72). Nos dois, o ajuste por item faz falta.
  - Fora da amostra, no DevEval: a regra complicada ganha nas 10 de 10 divisões, com
    vantagem de 182,2 e erro-padrão de 47,3 (quase 4 erros-padrão de zero).
  - Fora da amostra, no CoderUJB: ganha em 7 de 10, com vantagem de 5,2 e erro-padrão de
    4,8 (cerca de 1 erro-padrão de zero).
- **Comparando:** no DevEval, o "ajuste por bairro" melhora as previsões da semana que
  vem: a conclusão é firme. No CoderUJB, ele explica melhor o passado mas não melhora
  claramente a previsão: a conclusão é fraca. É essa a frase do resumo, "com apoio fora
  da amostra só no DevEval".

### 5.8 Correlação de Pearson: "as duas medidas andam juntas?"

- **Exemplo simples:** altura e peso de pessoas andam juntos, mas não perfeitamente:
  correlação perto de 0,7. Altura e número do telefone não têm relação: perto de 0.
  Temperatura em Celsius e em Fahrenheit são a mesma coisa em outra escala: 1.
- **Explicação:** a correlação vai de -1 a 1. Perto de 1, quando uma medida sobe a outra
  sobe junto. Perto de 0, não há relação.
- **No nosso estudo:** a pergunta é se os itens difíceis em texto são os mesmos itens
  difíceis em imagem. Simulamos quanto a correlação seria se a imagem só tirasse um valor
  fixo de todos os itens (a "faixa esperada") e comparamos com a real, a 10 px:
  - CoderUJB: real 0,62, faixa esperada de 0,65 a 0,79.
  - DevEval: real 0,59, faixa esperada de 0,74 a 0,79.
  - A correlação real fica abaixo da faixa em 2 dos 3 tamanhos no CoderUJB e nos 3 do
    DevEval. A exceção é o CoderUJB a 14 px: 0,75, dentro da faixa de 0,71 a 0,83.
- **Comparando:** se imagem e texto fossem como Celsius e Fahrenheit, a correlação seria
  a máxima que o ruído permite. Ela fica mais baixa que isso. A imagem não só tira
  pontos: ela **muda quais itens são difíceis**.

### 5.9 Confirmatório e exploratório

- **Exemplo simples:** um arqueiro que desenha o alvo antes de atirar e acerta o centro
  é bom. Um que atira primeiro e desenha o alvo em volta da flecha sempre "acerta".
- **Explicação:** o **pré-registro** é desenhar o alvo antes: escrever a análise antes de
  ver os dados. O que estava no plano é **confirmatório** e sustenta afirmações fortes. O
  que foi olhado depois é **exploratório**: serve de pista, não de prova. Onde o estudo
  fez diferente do plano, registra-se um **desvio**.
- **No nosso estudo:** os 10 gaps são confirmatórios. A rodada com o Claude é
  exploratória: ele perde de 1,8 a 6,3 pp, bem menos que os abertos, mas rodou com outra
  temperatura e por API. A análise de contaminação e a do último bloco de código também
  ficaram fora do plano. O artigo lista os desvios com data (Tabela A1).
- **Comparando:** os 10 gaps são flechas atiradas num alvo desenhado antes. O resultado
  do Claude é uma flecha atirada depois, em outro campo: interessante, mas o artigo não
  o usa como prova e não o mistura com a afirmação principal.

### 5.10 "O intervalo inclui zero"

- **Exemplo simples:** a pesquisa diz que o candidato A está 1 ponto à frente de B, com
  margem de 3. A diferença real pode ser de -2 a 4. Como zero está dentro, é empate
  técnico.
- **Explicação:** quando o IC 95% contém zero, não dá para afirmar que há diferença. É o
  mesmo que p maior que 0,05.
- **No nosso estudo:** o intervalo por item do Claude Opus no CoderUJB vai de -4,3 a 0,4.
  No DevEval vai de -2,9 a -0,6.
- **Comparando:** no CoderUJB, por esse intervalo, o Opus está em empate técnico entre
  texto e imagem. No DevEval, não: o intervalo inteiro é negativo. O artigo aponta isso
  na seção exploratória.

### 5.11 Tradução das frases do artigo

| Frase do artigo | Em português claro |
|---|---|
| "Os 10 intervalos agrupados ficam abaixo de zero" | Em todos os modelos e nos dois benchmarks, a perda com a imagem é real. |
| "o maior p de Holm é 0,0050" | Mesmo o mais fraco dos 10 resultados passa na correção rigorosa. |
| "IC 95% agrupado por projeto" | O intervalo conta os projetos como unidade, porque itens do mesmo projeto se parecem. |
| "o intervalo da diferença inclui zero" | Empate técnico: não dá para afirmar que há diferença. |
| "resistem à correção de BH" | Continuam significativos depois de descontar as muitas comparações. |
| "qui-quadrado = 40,2 com 4 gl" | Teste de Wald: os cinco modelos não perdem o mesmo tanto. |
| "desvio-padrão de item:condição de 1,39 [1,27; 1,51]" | A perda varia de item para item, e o intervalo está longe de zero. |
| "positiva nas 10 dobras" | O modelo com variação entre itens prevê melhor dados que não viu, nas 10 divisões. |
| "nenhum item sobrevive à correção de BH" | Há variação entre itens, mas não dá para apontar itens específicos. |
| "sem p" ou "exploratório" | Número mostrado como descrição, sem afirmação de significância. |

## 6. Piso, teto e a escala logit

### Piso e teto

- **Exemplo simples:** dois alunos fazem uma prova mais difícil. O que tirava 9 cai para
  5 (perdeu 4 pontos). O que tirava 2 cai para 1 (perdeu 1 ponto). O segundo não é mais
  resistente à prova difícil: ele só tinha menos a perder.
- **Explicação:** a taxa não passa de 0% nem de 100%. Quem está perto do piso não tem
  espaço para cair, e quem está perto do teto não tem espaço para subir.
- **No nosso estudo:** o Qwen2.5-VL tem o menor gap do CoderUJB, -12,9 pp. Mas ele passa
  em só 22,3% em texto, e em 68,1% dos itens nenhuma execução dele passa nem em texto.
- **Comparando:** o Qwen2.5-VL é o aluno que tirava 2. Seu gap pequeno em pp é em parte
  falta de espaço para cair. Por isso o artigo não diz que ele "lê imagens melhor".

### Logit

- **Exemplo simples:** subir de 50% para 60% de acertos é fácil. Subir de 98% para 99,5%
  é muito difícil, embora seja "só" 1,5 ponto. Uma régua justa deveria dar mais valor a
  esse segundo avanço.
- **Explicação:** o logit é uma régua que estica as pontas, perto de 0% e de 100%. Zero
  em logit é 50%. Ir de 50% para 27% vale 1 logit, e ir de 10% para 4% também vale cerca
  de 1 logit.
- **No nosso estudo:** a Tabela 1 mostra o gap em pp e o contraste em logit. No CoderUJB,
  o Qwen2.5-VL tem -12,9 pp e -2,37 logit; o Gemma tem -36,5 pp e -5,71 logit.
- **Comparando:** na régua justa, o Qwen2.5-VL continua sendo o que menos perde, mas a
  distância para os outros encolhe: em pp o Gemma perde quase 3 vezes mais, em logit
  perde cerca de 2,4 vezes mais. As duas escalas concordam na ordem, e o artigo só afirma
  a ordem.

O logit da Tabela 1 vem do modelo estatístico (seção 7), que compara cada item com ele
mesmo. Por isso ele é maior do que uma conversão direta das duas taxas daria.

## 7. O modelo estatístico (GLMM)

### Efeito fixo e efeito aleatório

- **Exemplo simples:** numa pesquisa sobre notas em 3 escolas específicas da cidade, cada
  escola interessa por si: quero saber a nota **daquela** escola. Os alunos, não: eles são
  uma amostra, e o que interessa é quanto os alunos variam, não a nota do João.
- **Explicação:** **efeito fixo** é o que se quer estimar caso a caso. **Efeito
  aleatório** é o que vem de uma amostra de uma população maior, e do qual só interessa a
  variação. Um modelo com os dois tipos é um **modelo misto**; para respostas de sim ou
  não, um **GLMM**.
- **No nosso estudo:** os cinco modelos são efeito fixo (são o alvo do estudo). Os itens
  e os projetos são efeito aleatório (amostras de tarefas possíveis).
- **Comparando:** os modelos são as 3 escolas, e os itens são os alunos. Por isso o
  artigo diz que nada se afirma sobre VLMs em geral: as "escolas" não foram sorteadas.

### Rasch e facetas

- **Exemplo simples:** a chance de um aluno acertar uma questão depende de duas coisas: o
  quanto ele sabe e o quanto a questão é difícil. Aluno forte em questão fácil quase
  sempre acerta.
- **Explicação:** o modelo de **Rasch** escreve isso como habilidade menos dificuldade,
  na escala logit. Cada fonte de variação do desenho é uma **faceta**. O Rasch de várias
  facetas acrescenta outras peças, como o corretor de uma redação.
- **No nosso estudo:** as facetas são modelo, item e condição. A condição (texto ou
  imagem) entra como uma peça a mais, igual ao "corretor mais rigoroso".
- **Comparando:** a imagem funciona como um corretor mais exigente que tira pontos de
  todo mundo. A pergunta secundária é se ele tira o mesmo tanto de toda questão.

### O termo item:condição

- **Exemplo simples:** a mesma prova é impressa em letra miúda. Se toda questão fica um
  pouco mais difícil por igual, é uma penalidade uniforme. Mas se as questões com tabelas
  ficam muito mais difíceis e as de texto corrido quase não mudam, a penalidade depende
  da questão.
- **Explicação:** o termo item:condição mede quanto a penalidade varia de item para item.
  Seu desvio-padrão perto de zero quer dizer penalidade uniforme. Grande quer dizer que
  alguns itens sofrem muito e outros quase nada.
- **No nosso estudo:** o desvio-padrão é 0,91 logit no CoderUJB (IC de 0,60 a 1,21) e
  1,39 no DevEval (IC de 1,27 a 1,51). Isso é 0,27 e 0,31 do desvio-padrão da própria
  dificuldade dos itens.
- **Comparando:** é a prova em letra miúda em que algumas questões sofrem mais. Os dois
  intervalos estão longe de zero. A variação da penalidade tem cerca de um terço do
  tamanho da variação da dificuldade normal entre itens, o que não é pouco.

## 8. Confiabilidade

### Confiabilidade e número de execuções

- **Exemplo simples:** você se pesa três vezes seguidas numa balança ruim: 70, 73 e 68
  kg. Uma pesagem só é pouco confiável. A média das três é melhor.
- **Explicação:** confiabilidade vai de 0 (puro ruído) a 1 (sempre o mesmo resultado). A
  fórmula de **Spearman-Brown** diz quanto ela sobe quando se tira a média de mais
  medidas: com o dobro de medidas, 2 x r / (1 + r).
- **No nosso estudo:** no DevEval em texto, a confiabilidade da nota de um item com 1
  execução é 0,76. Com 2 execuções sobe para 0,86. No geral, com 2 execuções ela vai de
  0,74 a 0,81 no CoderUJB e de 0,80 a 0,86 no DevEval.
- **Comparando:** cada execução do modelo é uma pesagem. A fórmula com r = 0,76 dá
  2 x 0,76 / 1,76 = 0,86, o valor do artigo. Foi essa conta que justificou usar 2 ou 3
  execuções por célula.

### Coeficiente G: o ranking é estável?

- **Exemplo simples:** num campeonato com muitos jogos, o campeão é quase sempre o melhor
  time. Num torneio de um jogo só, a sorte decide muito, e repetir o torneio poderia dar
  outro campeão.
- **Explicação:** a **teoria G** separa a variação total em partes (modelos, itens,
  execuções). O **coeficiente G** diz quão estável é a ordem dos modelos: perto de 1, o
  ranking se repetiria com outros itens. O **estudo D** usa essas partes para planejar
  quantas execuções e itens são necessários.
- **No nosso estudo:** o G vai de 0,92 a 0,98 no DevEval e de 0,84 a 0,94 no CoderUJB,
  com uma exceção: 0,61 no CoderUJB a 12 px, com IC de 0,02 a 0,85. O Gemma e o Qwen3.5
  9B trocam de posição entre texto e imagem com probabilidade 0,98 no DevEval e 0,78 no
  CoderUJB.
- **Comparando:** o DevEval é o campeonato longo: o ranking é firme. O CoderUJB a 12 px é
  o torneio de um jogo: o intervalo de 0,02 a 0,85 diz que quase não sabemos se a ordem
  se repetiria. O artigo põe isso nas limitações.

## 9. Validade

### Validade e construto

- **Exemplo simples:** uma balança que marca sempre 2 kg a mais é confiável (repete o
  mesmo valor) e não é válida (o valor está errado). E uma prova de matemática escrita em
  inglês mede também inglês.
- **Explicação:** validade é o número medir o que dizemos que mede. O **construto** é a
  habilidade que se quer medir. **Variância irrelevante ao construto** é quando a nota
  muda por algo fora dessa habilidade, como o inglês na prova de matemática.
  **Subrepresentação** é quando o teste cobre menos do que o nome promete.
- **No nosso estudo:** o construto é completar uma função ou um método usando o código
  do repositório como contexto. Em quatro pares de modelo e benchmark, a fonte de 14 px
  rende de 4,1 a 8,9 pp a mais que a de 12 px.
- **Comparando:** o tamanho da fonte é o "inglês" da nossa prova. Se ler letra pequena
  não faz parte da habilidade que queremos medir, esses 4 a 9 pp são variância
  irrelevante. E como o efeito é sistemático (repetir não o faz sumir), é um problema de
  validade, não de confiabilidade: é a balança dos 2 kg a mais, não a balança que oscila.

### DIF (funcionamento diferencial do item)

- **Exemplo simples:** uma questão de matemática usa uma história sobre beisebol. Alunos
  que sabem a mesma matemática, mas não conhecem beisebol, erram mais. A questão está
  medindo outra coisa além de matemática.
- **Explicação:** DIF é um item ficar mais difícil para um grupo ou condição por um
  motivo fora da habilidade. Só precisa ser corrigido quando esse motivo é irrelevante ao
  construto.
- **No nosso estudo:** o DIF é o termo item:condição da seção 7: itens que ficam mais
  difíceis especificamente em imagem. Ele existe (desvio-padrão de 1,39 no DevEval), mas
  nenhum item individual foi identificado (0 de 3384 depois da correção).
- **Comparando:** sabemos que existem "questões de beisebol" no benchmark, mas não
  conseguimos dizer quais são. E não sabemos se o motivo é irrelevante (layout da página)
  ou relevante (o item exige ler muito contexto), então o artigo reporta e não corrige.

### Contaminação

- **Exemplo simples:** um aluno que viu o gabarito antes da prova tira 10 sem saber a
  matéria.
- **Explicação:** contaminação é o modelo ter visto a solução no treino e reproduzi-la de
  memória. A nota sobe sem a habilidade ser maior.
- **No nosso estudo:** marcamos um item quando outro modelo reproduz a solução de
  referência exatamente: 25 itens no CoderUJB e 149 no DevEval. Sem esses itens, 39 dos
  40 gaps ficam menos negativos, e todos continuam negativos. Só nos itens marcados, o
  gap vai de -77,3 a -32,7 pp no CoderUJB.
- **Comparando:** tirando da turma as questões com gabarito vazado, a conclusão não muda:
  a imagem ainda piora. Mas justamente nessas questões a queda é maior, o que sugere que
  "copiar de memória" funciona melhor em texto. O artigo trata isso como associação, não
  como causa (ver seção 10).

## 10. Causa e associação

- **Exemplo simples:** cidades com mais sorveterias têm mais afogamentos. Sorvete não
  causa afogamento: o calor aumenta os dois. Para saber se um remédio funciona, sorteia-se
  quem toma e quem não toma. Aí a diferença só pode vir do remédio.
- **Explicação:** numa **intervenção**, nós decidimos quem recebe o quê, e a diferença é
  causal. Numa **associação**, duas coisas aparecem juntas sem que tenhamos controlado
  nenhuma, e pode haver uma terceira explicação.
- **No nosso estudo:**
  - Intervenção: nós decidimos que cada item aparece em texto e em imagem. O gap de
    -28,3 pp é causado pela troca.
  - Associação: itens contaminados perdem mais. Não escolhemos quais itens são
    contaminados, e eles também são os que mais passam em texto, então têm mais a perder.
- **Comparando:** o gap é o remédio sorteado. A contaminação é a sorveteria. E mesmo o
  gap tem um limite: ao trocar texto por imagem mudam juntos a modalidade, o número de
  tokens e o layout. Sabemos que o pacote causa a perda, não qual parte dele.

## 11. Como ler a Tabela 1 e a Figura 1

Uma linha da Tabela 1, como exemplo (Gemma 4 12B, CoderUJB):

| Coluna | Valor | Como ler |
|---|---|---|
| Texto (%) | 44,8 | Ponto de partida: passa em 44,8% com o contexto em texto. |
| Gap (pp) | -36,5 | Com imagem, passa 36,5 pontos percentuais a menos. |
| IC 95% | [-44,7; -28,3] | A perda real deve estar nessa faixa. Toda abaixo de zero. |
| Contraste (logit) | -5,71 | A mesma perda na régua que desconta piso e teto. |
| IC 95% | [-6,63; -4,80] | A faixa da perda em logit. Também toda abaixo de zero. |
| Razão de tokens | 0,18 | A imagem usa 18% dos tokens do texto. |

Na Figura 1, cada modelo é um ponto com uma barra (o IC 95%). A linha vertical é zero.
Ponto e barra à esquerda de zero: o modelo perde com a imagem. As 10 barras estão à
esquerda.

## 12. Resumo em cinco frases

1. Com o contexto em imagem, os cinco modelos abertos passam menos testes: 28,3 pp a
   menos no CoderUJB e 26,1 pp no DevEval, em média.
2. Os 10 intervalos ficam abaixo de zero, e o resultado mais fraco tem p de Holm de 0,0050.
3. A imagem usa de 0,18 a 0,70 dos tokens do texto: economiza custo, mas perde acerto.
4. A perda não é igual entre os modelos (qui-quadrado de 40,2 e 127,3) nem entre os itens
   no DevEval; no CoderUJB a evidência sobre itens é mais fraca, e em nenhum dos dois
   sabemos apontar quais itens.
5. O resultado vale para este jeito de renderizar e para esta tarefa, e não separa "leu
   errado" de "programou errado".
