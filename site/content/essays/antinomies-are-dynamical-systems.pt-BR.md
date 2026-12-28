+++
title = "antinomias são sistemas dinâmicos"
slug = "antinomias-sao-sistemas-dinamicos"
status = "draft"
excerpt = "o que um modelo de duas variáveis esclarece sobre equilíbrio, oscilação, aprisionamento, colapso e os limites de formalizar a oposição social"
+++

# antinomias são sistemas dinâmicos

uma antinomia não são dois substantivos em lados opostos de uma página, mas uma
relação que persiste no tempo.

liberdade e autoridade, autonomia e coordenação, competição e cooperação só
se tornam antinômicas quando cada tendência ajuda a produzir, viabilizar ou
delimitar a outra. se um dos lados pode desaparecer e a relação continuar
igual, o par ainda pode descrever um conflito ou uma troca entre vantagens,
mas não descreve uma antinomia. nossa tese diz respeito a uma produção recíproca,
não a uma simetria verbal.

é por isso que vale a pena tratar antinomias como sistemas dinâmicos. isso
não quer dizer que toda contradição social seja secretamente uma equação,
nem que uma pequena simulação possa decidir uma questão política. quer dizer
que toda explicação séria precisa especificar estados, relações, mudanças,
atrasos, restrições e condições nas quais um padrão persiste ou se rompe.
sem isso, a palavra «equilíbrio» pode esconder vários resultados incompatíveis.

o primeiro modelo desse projeto torna concreta essa distinção. ele mostra que as
mesmas duas capacidades e a mesma regra de resposta podem chegar a um
equilíbrio reproduzido, alternar numa oscilação de período dois, ficar presas
num estado assimétrico ou permanecer juntas abaixo de um limiar de
viabilidade declarado. também mostra onde um equilíbrio estável pode perder a
estabilidade sem que nenhuma das capacidades desapareça.

são conclusões, mas conclusões sobre um domínio formal. o modelo não
demonstra que a história obedece às suas equações. seu valor é mais modesto
e mais útil: ele converte uma metáfora filosófica imprecisa em várias
afirmações que evidências posteriores podem sustentar, revisar ou rejeitar.

## o que se herda e o que se reconstrói

no [*Sistema das contradições econômicas ou filosofia da miséria*](https://www.gutenberg.org/cache/epub/444/pg444-images.html),
de 1846, Pierre-Joseph Proudhon distingue a antinomia de uma contradição lógica.
uma antinomia contém «dois termos, necessários um ao outro, mas sempre
opostos». seus exemplos tratam de categorias econômicas cujos
efeitos úteis e destrutivos não podem ser separados pela simples escolha
de um lado.

essa formulação fornece a herança: necessidade mútua, oposição e uma relação
cujo movimento não se entende isolando um dos termos. ela não fornece um
modelo dinâmico moderno. Proudhon também descreve ideias superiores,
reconciliações e períodos econômicos em série, de maneiras que não se ajustam
com facilidade ao vocabulário usado aqui.

a posterior [*Filosofia do progresso*](https://theanarchistlibrary.org/library/pierre-joseph-proudhon-the-philosophy-of-progress)
reforça o lado antiabsolutista dessa herança. o progresso ali significa movimento,
transformação e abertura à revisão, em vez de uma ordem final fixa. Proudhon se
opõe a aceitar propriedade, comunismo, centralização, federalismo ou outro princípio
qualquer em um sentido exclusivo e absoluto. retroalimentação, espaço de estados,
atratores, bifurcação e varredura de parâmetros pertencem, contudo, a uma linguagem
formal posterior.

essa distinção importa porque um vocabulário retrospectivo pode esclarecer um
problema antigo ao mesmo tempo em que o reescreve. chamar Proudhon de ciberneticista
antes da cibernética trocaria interpretação por anexação. a afirmação mais
estreita é que uma reconstrução cibernética pode testar o que se segue quando se
representa capacidades opostas como variáveis que se afetam mutuamente.

[*A miséria da filosofia*](https://www.marxists.org/archive/marx/works/1847/poverty-philosophy/), de Marx,
continua sendo um aviso dentro dessa reconstrução. Marx acusa Proudhon de transformar relações produzidas
historicamente em categorias abstratas e depois tomar a sequência dos
conceitos como movimento histórico. uma simulação pode repetir o erro em
notação mais recente. equações não se tornam históricas porque as variáveis
têm nomes políticos. uma antinomia formal justifica seu uso ao produzir
distinções, indicar condições de fracasso e poder, enfim, ser comparada com
observações e explicações rivais.

## dos termos opostos a uma regra de resposta

o [modelo mínimo de duas variáveis](https://github.com/cyborg-nomade/cybernetic-mutualism/blob/main/models/antinomy/README.md)
representa uma relação estipulada entre a capacidade de autonomia local, A,
e a capacidade de coordenação coletiva, C. ambas variam de zero a um.
autonomia é a capacidade das unidades locais de iniciar, variar ou recusar uma ação.
coordenação é a capacidade da mesma relação de alinhar ações, reunir informações ou
manter compromissos comuns.

essas não são medidas de liberdade e autoridade de uma sociedade inteira.
são capacidades adimensionais num sistema simplificado. uma atualização é
um intervalo de resposta, não um dia, ano ou época histórica.

o modelo atualiza cada capacidade a partir de quatro influências: apoio
comum, persistência própria, estímulo pela outra capacidade e inibição pela
outra capacidade. uma resposta sigmoide mantém os valores dentro dos
limites. a varredura publicada mantém a persistência e o estímulo
constantes enquanto varia o apoio comum e a oposição.

a simetria é deliberadamente severa. ambas recebem o mesmo apoio, persistem
à mesma taxa, afetam uma à outra com a mesma intensidade e se atualizam no
mesmo instante. assim fica legível a primeira pergunta: um sistema acoplado
mínimo distingue vários resultados antes de acrescentarmos assimetria,
instituições, atores ou história?

a resposta é sim. em 2.337 células de parâmetros, com sete pequenas
perturbações iniciais por célula, o mapa modal contém 621 equilíbrios, 206
oscilações, 544 aprisionamentos, 951 estados de baixa viabilidade
classificados operacionalmente como colapso e 15 células sem resolução.
as contagens não estimam a frequência desses resultados no mundo.
elas descrevem a geometria da grade de parâmetros escolhida.

## o balanço não é um único resultado

é fácil entender mal a palavra equilíbrio. no modelo, ela quer dizer que
mudanças sucessivas se tornam desprezíveis enquanto as duas capacidades
permanecem acima do limiar de viabilidade e nenhuma predomina sobre a outra
por mais do que a diferença estipulada. nada nessa definição diz que o
equilíbrio é justo, eficiente ou desejável. é um ponto fixo reproduzido
pela regra de atualização.

oscilação quer dizer que o sistema se repete depois de duas atualizações,
mas não depois de uma. cada capacidade responde ao estado anterior, e uma inibição
cruzada suficientemente forte faz a correção passar do ponto. o resultado
não é uma indecisão em torno de um centro harmonioso subjacente. a própria
alternância é o padrão duradouro.

o aprisionamento é um resultado fixo e assimétrico. uma capacidade permanece
alta e a outra, baixa. como as equações são simétricas, o modelo contém
aprisionamentos espelhados. uma pequena diferença inicial pode selecionar
qual capacidade predomina mesmo quando os parâmetros não privilegiam
nenhuma. regras idênticas não precisam produzir um resultado igual.

colapso é o rótulo mais perigoso. aqui, ele significa apenas que ambos os valores
de longo prazo ficam abaixo de 0,1. é uma condição declarada de viabilidade
conjunta, não o desaparecimento de uma instituição, a desintegração da
sociedade ou uma singularidade matemática. mudar o limiar pode mudar a
classificação. o exemplo representativo resiste a verificações com limiares
próximos, mas o conceito continua operacional e contestável.

bifurcação não é um quinto destino. é uma mudança qualitativa no comportamento
do sistema à medida que mudam os parâmetros. o mapa assinala 115 células
adjacentes a uma mudança na estabilidade local do ponto fixo simétrico.
essas células são candidatas a uma análise de continuação mais precisa.
elas mostram onde o equilíbrio pode deixar de se sustentar, não o que cada trajetória
deve se tornar.

as 73 células em que perturbações iniciais selecionam classificações
diferentes são tão importantes quanto as demais. uma configuração de
parâmetros pode conter mais de um atrator ou convergir devagar demais para
que a janela atual resolva a questão. um mapa de regimes que apagasse essas
divergências ficaria mais limpo, e diria menos.

## o que a varredura sustenta

a primeira conclusão é que *equilíbrio* puro deveria ser aposentado enquanto descrição
suficiente. equilíbrio, oscilação e aprisionamento assimétrico não são
variações poéticas: cada um tem trajetórias, propriedades de estabilidade e
implicações políticas distintas. o colapso difere deles porque depende de
um juízo explícito de viabilidade. a bifurcação pertence à mudança dos
parâmetros, não à lista de estados de longo prazo.

a segunda conclusão é que o acoplamento desempenha um trabalho formal. numa ablação
por amostragem, o estímulo recíproco e a oposição se cancelam, de modo que
cada variável responde apenas ao apoio comum e ao próprio estado anterior.
essa versão desacoplada produz equilíbrio ou baixa viabilidade nos níveis
de apoio testados, mas não aprisionamento nem oscilação acoplada. os efeitos
cruzados são necessários para esses resultados no modelo amostrado.

isso não prova que uma federação, empresa, comuna ou Estado real contenha
os efeitos cruzados propostos. apenas indica o que uma afirmação empírica deveria mostrar.
autonomia e coordenação precisam afetar uma à outra de maneiras dirigidas e observáveis.
um choque comum que move ambas não pode simplesmente receber o nome de acoplamento.

a terceira conclusão é negativa: o modelo não precisou de adaptação. o
manifesto incluía adaptação entre as linguagens que poderiam formalizar
antinomias, mas persistência, saturação, atraso na resposta e sinal de
retroalimentação já bastam para gerar os quatro regimes operacionais. isso
estreita a tese formal. a adaptação pode ser importante em modelos posteriores, mas
não explica distinções produzidas sem ela.

a quarta conclusão é outro limite: o estímulo recíproco e a oposição entram
nas equações atuais apenas por sua diferença. a varredura não permite
identificá-los em separado. uma relação de muito estímulo e muita oposição
pode ser formalmente idêntica a outra com ambos mais fracos se o efeito
líquido for o mesmo. o modelo demonstra consequências do acoplamento líquido,
não uma decomposição empírica entre cooperação e conflito.

essas conclusões conservam provisoriamente a tese de que a dinâmica cibernética
pode formalizar antinomias, mas não elevam sua confiança acima da conjectura.
o modelo distingue resultados que a prosa não distinguia, mas simetria,
tempo síncrono, a função de resposta escolhida e a ausência de casos medidos
continuam sendo pontos de possível fracasso.

## uma antinomia exige evidências

com o modelo, fica mais difícil usar a palavra *antinomia*. o que é uma melhoria.

não basta dar nome a dois valores que parecem opostos. uma candidata a antinomia
deve especificar a instituição ou relação em que surgem as capacidades, a
janela de observação, os efeitos dirigidos, os atrasos e as condições em que
cada lado viabiliza ou restringe o outro. precisa distinguir a produção mútua
de uma compensação temporária, da dependência unilateral e de respostas
independentes a uma causa comum.

considere a autonomia e a coordenação numa federação. padrões comuns podem
aumentar a capacidade local tornando portáteis informações e recursos.
experiências locais bem-sucedidas podem ampliar a capacidade de coordenação
da federação ao fornecer variedade e conhecimento. os mesmos padrões
podem restringir a recusa local, enquanto vetos locais podem inibir a ação
comum. a elegância do exemplo não resolve se esses efeitos existem, em que
direção correm e com que atraso.

a persistência tampouco confere legitimidade. um aprisionamento explorador
pode ser estável. uma oscilação pode distribuir os custos de forma assimétrica.
um equilíbrio pode manter as variáveis modeladas dentro dos seus intervalos
exportando danos a pessoas e condições fora da fronteira do sistema. escolher
variáveis e limiares de viabilidade já é uma questão política. a dinâmica
esclarece consequências, mas não escolhe os valores para julgá-las.

## o que muda agora

o modelo ganhou para si um teste mais duro, não uma mitologia maior.

a próxima rodada de robustez vai romper a simetria. autonomia e coordenação
receberão persistência, estímulo, inibição e tempos distintos. a atualização
síncrona será comparada a respostas assíncronas, e a sigmoide a outra função
de resposta limitada. as distinções entre regimes precisam resistir a
perturbações especificadas de antemão, em vez de serem salvas depois da
inspeção. se desaparecerem sob mudanças modestas, a tese formal voltará
a ser restringida.

o próximo passo empírico escolherá uma instituição e pré-registrará
indicadores observáveis de autonomia, coordenação, efeitos recíprocos,
dinâmicas desacopladas e choques comuns. essa comparação é decisiva.
o modelo simplificado começa impondo uma relação antinômica. a evidência
precisa determinar se algum candidato real merece o nome.

dizer que antinomias são sistemas dinâmicos não é anunciar uma lei da
história. é trocar uma oposição sugestiva por um programa de pesquisa.
nomear os estados, especificar a relação, acompanhar as mudanças, testar
as rivais e registrar as condições em que o padrão não sobrevive.
