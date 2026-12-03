# Fibra óptica DTS içada por drone: resumo dos resultados

**Ensaio de 19/11/2026, das 11:35 às 11:54 (São Paulo, UTC−3).**

Um drone DJI Matrice 350 RTK levantou a ponta de uma fibra óptica de 130 m. O DTS
(sensor distribuído de temperatura) mediu a temperatura ao longo de toda a fibra. A
ideia é obter o **perfil vertical de temperatura do ar** e usar a telemetria do
drone (altura, inclinação e direção) como indicador do vento.

A montagem segue a de Higgins et al. (2018) [1], que suspenderam uma fibra DTS num
drone para medir a transição matinal da camada limite. Antes disso, fibras DTS já
tinham sido usadas na atmosfera em montagens fixas [2] e suspensas em balão cativo
[3]. Já o uso da atitude do drone
como anemômetro segue a literatura de estimativa de vento por multirrotores
[5–10]. As referências numeradas estão no [fim do documento](#referências).

| Evento | Horário | Detalhe |
| --- | --- | --- |
| Decolagem | 11:36:38 | |
| Subida em patamares | 11:36:38 – 11:40:52 | 11 paradas de ~10 m |
| Pairando no topo | 11:40:52 – 11:50:48 | 106,7 m, estável a ±0,2 m |
| Descida | 11:50:48 – 11:51:48 | |
| Pouso | 11:51:48 | |

Com o drone no topo, sobram ≈ 23 m de fibra no chão. A partir daí, a altura de um
ponto da fibra é estimada como **z ≈ posição na fibra − 23,3 m**, supondo a fibra
vertical.

> **Atenção: os resultados são preliminares.** Ainda não temos os dados brutos do
> DTS, só as imagens. As temperaturas dos gráficos 3, 4 e 7 foram extraídas das cores
> do heatmap, com erro de ~±0,5 °C. Os números servem para indicar tendências e devem
> ser refeitos quando o CSV do DTS estiver disponível.

---

## 0. Perfis originais do DTS

![Perfis DTS originais](documentos/GraficoLinhas_profTerra_SEL.png)

**O que mostra:** temperatura ao longo dos 130 m de fibra em seis instantes. Este
gráfico vem do próprio DTS.

**Principais pontos:**
- **11:35:48 (antes de decolar):** a fibra está toda no chão, a ~32 °C.
- **11:42:17 (drone no topo):** a fibra no ar cai para 27–28 °C e esfria levemente
  com a altura.
- **11:48:18 e 11:50:21:** a fibra no ar está mais quente (28–31 °C) e tem gradiente
  vertical mais forte.
- **11:52:12 e 11:53:12 (depois do pouso):** a fibra volta ao chão e aquece
  rapidamente ao sol, até 37–45 °C.
- **Trecho de 8 a 18 m:** os picos de até 45 °C aparecem nesse trecho. Ele fica no
  chão durante todo o ensaio, ao sol.

---

## 1. Voo do drone

![Voo do drone](graficos/1_voo_drone.png)

**O que mostra:** altura, pitch e roll do drone, tirados do log de voo DJI
decodificado com o dji-log-parser [13]. As faixas coloridas marcam subida
(azul), pairando (cinza) e descida (laranja).

**Principais pontos:**
- A subida foi feita em **11 degraus de ~10 m**. Cada degrau tem 15–20 s parado, o
  que permite medir em cada altura (veja o gráfico 5).
- O drone ficou **~10 min pairando a 106,7 m**.
- O **pitch** chega a cerca de −5° logo depois de 11:41. Depois de ~11:46 ele cai para
  −2 a −3°. Isso indica que o drone precisou de menos força para segurar a posição,
  ou seja, que o vento enfraqueceu.
- O roll ficou pequeno (±1,5°). Quase toda a inclinação está num único eixo.

**Por que a inclinação indica o vento:** um multirrotor pairando precisa inclinar
contra o vento para que a componente horizontal do empuxo equilibre o arrasto. Quanto
mais vento, maior a inclinação. Esse princípio é usado para medir vento sem
anemômetro, só com os sensores de atitude do drone [5–10]. A relação quantitativa
está no gráfico 5.

**Cuidado:** a inclinação mistura dois efeitos, o **vento** e a **tração da fibra**.
Ainda não dá para separar os dois.

---

## 2. Heatmap do DTS com as fases do voo

![Heatmap com fases](graficos/2_heatmap_com_fases_do_voo.png)

**O que mostra:** o heatmap original do DTS (eixo x = posição na fibra, eixo y =
horário) com os eventos do voo sobrepostos. A **linha tracejada** é o ponto em que a
fibra sai do chão (130 m − altura do drone).

**Principais pontos:**
- A linha tracejada coincide com a **mudança de cor** no heatmap. À direita dela a
  fibra está no ar e mais fria (azul). À esquerda está no chão e mais quente. Essa
  coincidência **valida o alinhamento** entre os relógios do drone e do DTS, e também
  a hipótese de fibra vertical.
- De 11:44 a 11:50, a fibra no ar fica **mais quente** (passa do azul para o verde).
  É a mesma janela em que a inclinação do drone diminui.
- Depois do pouso (11:52), toda a fibra aquece rápido no chão.

**Cuidado:** a fibra no ar sob sol direto pode ficar mais quente que o ar, um erro
que depende do vento e da radiação [4]. Isso afeta todas as temperaturas da fibra
no ar deste ensaio.

---

## 3. Perfil vertical de temperatura T(z)

![Perfil vertical de temperatura](graficos/3_perfil_vertical_Tz.png)

**O que mostra:** a temperatura média da fibra em função da altura estimada, em duas
janelas com o drone no topo. A linha pontilhada é o ajuste linear acima de 5 m.

| Janela | Vento (pela inclinação) | Gradiente |
| --- | --- | --- |
| 11:41–11:45 | mais forte | **−1,8 °C / 100 m** |
| 11:46–11:50 | mais fraco | **−3,5 °C / 100 m** |

**Principais pontos:**
- Nas duas janelas, a temperatura **cai com a altura mais rápido que a adiabática
  seca** (−0,98 °C/100 m). Esse perfil super-adiabático é o esperado perto do meio-dia
  na camada superficial, com o solo aquecido e a camada convectiva instável [11].
- Com **menos vento**, o perfil fica **mais quente e mais inclinado**. A explicação
  provável é que o vento mistura menos o ar e o calor do solo se acumula embaixo.
- Nos primeiros ~10 m a temperatura sobe forte em direção ao solo, chegando a
  30–34 °C.

**Cuidado:** os perfis pressupõem fibra vertical. As oscilações de ±0,5 °C estão
dentro do erro da extração pela imagem.

---

## 4. Indicador de vento × temperatura da fibra

![Vento x temperatura](graficos/4_vento_x_temperatura.png)

**O que mostra:**
- **Em cima:** temperatura média da fibra entre 33 e 125 m. Com o drone no topo,
  isso corresponde a ~10–100 m de altura.
- **Embaixo:** inclinação do drone contra o vento (−pitch).

**Principais pontos:**
- A fibra esfria de 32 °C (no chão) até **27,3 °C por volta de 11:42**, quando o
  vento é mais forte. Depois aquece até ~29,6 °C às 11:49, enquanto o vento enfraquece.
- Com o drone pairando, a **correlação é r = −0,78**: quanto mais inclinação (mais
  vento), mais fria a fibra.

**Cuidado:** as duas séries têm tendência lenta e são poucos minutos de dado, então r
alto não prova causa. A radiação solar também estava subindo nesse horário. A
hipótese física é plausível, mas precisa de mais ensaios para ser confirmada. Há dois
caminhos possíveis: o vento mistura o ar e reduz o gradiente, ou o vento ventila a
fibra e reduz o aquecimento dela pelo sol [4]. Os dois esfriam a fibra.

---

## 5. Perfil vertical do vento

![Perfil vertical do vento](graficos/5_perfil_vertical_vento.png)

**O que mostra:** em cada patamar da subida, a inclinação média do drone, convertida
em vento relativo ao topo por v ∝ √(tan θ). As curvas tracejada e pontilhada são leis
de potência de referência, v ∝ z^α, com α = 0,10 e 0,25 [11, 12]. Dados em
[`graficos/patamares_subida_vento.csv`](graficos/patamares_subida_vento.csv).

**Como a inclinação vira vento:** este é o modelo quase-estático de "ponto de massa",
usado por Neumann & Bartholmai (2015) [5] e Palomaki et al. (2017) [6]. Pairando, o
empuxo T equilibra o peso na vertical e o arrasto na horizontal:

- vertical: T cos θ = m g
- horizontal: T sin θ = ½ ρ C_D A v²

Dividindo uma equação pela outra, tan θ = ρ C_D A v² / (2 m g), ou seja, **v ∝ √(tan θ)**.
Como só usamos a razão em relação ao topo, os coeficientes desconhecidos (C_D, A, m)
se cancelam, **desde que não mudem entre os patamares**. Na literatura, esse método
alcança erros de ~0,3–0,5 m/s na velocidade [6, 9]. Isso exige calibração contra um
anemômetro, que ainda não fizemos. Modelos dinâmicos completos do drone melhoram a
precisão e a resposta a rajadas [7, 8], e já foram usados para perfilar o vento em
subida [8].

**Principais pontos:**
- A inclinação cresce de **0,7° a 11 m** para **5,2° a 106 m**.
- Acima de ~40 m o vento vem consistentemente **de oeste (W)**. Abaixo de 30 m a
  inclinação é pequena demais para definir a direção.
- O ajuste dá **α ≈ 0,41**, acima do típico (0,10–0,25), ou seja, um vento que
  cresce com a altura mais do que o normal.

**Cuidado:** a cada degrau o drone carrega mais fibra, e isso quebra a hipótese de
coeficientes constantes de duas formas:

- **Arrasto:** a fibra pendurada acrescenta arrasto horizontal, o que **aumenta** a
  inclinação.
- **Massa:** o peso suspenso aumenta o m efetivo, o que **reduz** a inclinação para o
  mesmo vento. A corrente da bateria sobe de 9,2 para 14,4 A, o que confirma a carga
  crescente.

O efeito do arrasto deve dominar, e por isso **o α real provavelmente é menor** do que
o ajustado. Para corrigir, é preciso modelar a fibra (peso e arrasto) ou repetir a
subida sem fibra.

---

## 6. Rosa do vento (drone × INMET)

![Rosa do vento](graficos/6_rosa_do_vento.png)

**O que mostra:**
- **Pontos:** cada ponto é a média de 5 s com o drone acima de 30 m. O ângulo é a
  direção de onde vem o vento, o raio é a inclinação, e a cor indica o horário.
- **Setas:** médias de cada metade do período pairando.
- **Linhas pretas:** a estação INMET A711 (São Carlos), vento a 10 m [14].

A direção vem do azimute da inclinação. O drone se inclina **para dentro** do vento,
então a direção da inclinação (o yaw somado ao ângulo entre pitch e roll) aponta de
onde o vento vem [6, 9].

| Fonte | Direção | Intensidade |
| --- | --- | --- |
| Drone, 11:41–11:45 | 264° (W) | 4,3° de inclinação |
| Drone, 11:46–11:50 | 288° (WNW) | 2,6° de inclinação |
| INMET, 14:00 UTC (11h local) | 333° | 1,7 m/s |
| INMET, 15:00 UTC (12h local) | 273° | 1,5 m/s |

**Principais pontos:**
- Durante o voo o vento vem de **oeste** e **gira levemente para WNW** enquanto
  enfraquece.
- O INMET passa de NNW (11h) para W (12h), e o voo cai entre esses dois registros. A
  direção do drone **concorda com a leitura das 12h**.

**Cuidado:** o INMET registra uma vez por hora, a 10 m de altura e em outro local. O
drone estava a ~100 m. A comparação vale como validação qualitativa.

---

## 7. Rajadas × flutuação da temperatura

![Rajadas x flutuação](graficos/7_rajadas_x_flutuacao_temperatura.png)

**O que mostra:**
- **Inclinação total:** a inclinação do drone, combinando pitch e roll.
- **Rajadas:** o desvio-padrão da inclinação em 30 s.
- **Flutuação de temperatura:** o desvio-padrão em 30 s da temperatura da fibra no ar,
  depois de remover a tendência de 2 min.

**Principais pontos:**
- Com o drone pairando, as rajadas têm média de **0,42°** e o pico chega a **0,76°
  às 11:48:22**.
- A **correlação rajadas × flutuação é praticamente nula (r = +0,10)**.
- A flutuação da temperatura é muito pequena (< 0,1 °C) enquanto o drone paira. Ela
  só cresce na descida e no pouso, quando a fibra toca o solo quente.

**Cuidado:** este é o gráfico mais limitado pela falta dos dados brutos. A extração
pela imagem e a suavização do próprio heatmap apagam as variações rápidas. **Não dá
para concluir nada sobre rajadas** até termos o CSV do DTS. A própria fibra também
tem tempo de resposta finito, que amortece flutuações rápidas [2]. Além disso, o
modelo quase-estático do gráfico 5 responde mal a rajadas; para isso são melhores os
modelos dinâmicos [7, 8].

---

## Resultados preliminares: o que já dá para afirmar

Já temos resultados preliminares, mas eles valem coisas diferentes. Alguns são
achados sobre o **método**; outros ainda são só **indícios**. Em uma frase: *demonstramos a
viabilidade do método e obtivemos indícios consistentes com a física esperada.*

**Razoavelmente sólidos**

1. **O método funciona.** A fibra içada pelo drone mediu um perfil vertical de
   temperatura até ~100 m. Isso reproduz, num contexto novo, a montagem de Higgins
   et al. (2018) [1].
2. **Os relógios do drone e do DTS batem.** O ponto em que a fibra sai do chão,
   calculado pela altura do drone, coincide com a mudança de cor no heatmap
   (gráfico 2). Isso também indica que a fibra ficou quase vertical.
3. **O ar estava instável**: a temperatura cai com a altura mais rápido que a
   adiabática seca. O sinal desse resultado é robusto, mesmo com o erro da extração
   pela imagem.
4. **A direção do vento** dada pela inclinação do drone (oeste) concorda com o INMET
   (gráfico 6).

**Indícios, que precisam de mais dados**

- **Os valores do gradiente** (−1,8 e −3,5 °C/100 m). A tendência é provável, mas o
  número exato depende do CSV bruto do DTS e de corrigir o aquecimento da fibra pelo
  sol [4].
- **A correlação vento × temperatura (r = −0,78).** As duas séries mudam devagar,
  então 10 min de voo equivalem a poucas amostras independentes, talvez 3 a 5. Isso
  basta para levantar a hipótese, não para comprová-la.
- **O α ≈ 0,41 do perfil de vento.** Esse valor está distorcido pela fibra (veja
  abaixo).

**Sem conclusão possível**

- Rajadas × flutuação de temperatura (gráfico 7).

---

## Questões em aberto

### 1. Separar o efeito da fibra do efeito do vento

A inclinação do drone só indica o vento se soubermos quanto dela vem da fibra. A
fibra age sobre o drone de três formas:

| Efeito | O que faz com a inclinação | Evidência neste ensaio |
| --- | --- | --- |
| **Arrasto** | O vento empurra a fibra, e ela puxa o drone na direção do vento: **aumenta** a inclinação. | Provável causa do α alto (gráfico 5). |
| **Peso** | Aumenta a carga do drone: **reduz** a inclinação para o mesmo vento. | A corrente da bateria sobe de 9,2 para 14,4 A na subida. |
| **Ancoragem no chão** | Se a fibra ficar esticada até o carretel, ela puxa o drone **na direção do carretel**. | Não medido. Pode distorcer até a direção do vento. |

Formas de separar:

- **Voo de referência sem fibra.** Mesma subida em degraus, logo antes ou depois do
  voo com fibra. A diferença de inclinação em cada altura isola o efeito da fibra. É
  o teste mais barato e o mais informativo.
- **Célula de carga no ponto de fixação** no drone. Mede diretamente a força e o
  ângulo com que a fibra puxa.
- **Modelo de cabo.** A fibra tem diâmetro e massa por metro conhecidos, então dá
  para calcular o arrasto e o peso dela e descontar do equilíbrio de forças do
  gráfico 5.
- **Calibração contra anemômetro.** Pairar ao lado de uma torre ou de um sônico, como
  em [6, 9], para converter inclinação em m/s.
- **Registrar a posição do carretel** em relação ao drone em todos os voos.

### 2. Medir o vento em outras alturas com o drone parado a 100 m

Hoje a inclinação do drone dá o vento **só no topo**. O perfil de vento do gráfico 5
veio da subida, quando cada degrau carregava uma quantidade diferente de fibra, e é
isso que distorce o α. Há três caminhos para medir o vento ao longo da fibra:

| Caminho | Como funciona | Prós | Contras |
| --- | --- | --- | --- |
| **Fibra aquecida (AHFO)** [15, 16] | Um cabo com dois trechos, um aquecido por corrente elétrica e outro não. Quanto mais vento, mais calor o trecho aquecido perde, então a diferença de temperatura entre os dois dá a velocidade do vento **em cada ponto**. | Técnica publicada e validada em túnel de vento: resolução de 0,3 m e 1 s [16]. Dá o perfil completo de vento, sincronizado com o de temperatura, com o mesmo DTS. | Peso extra (cabo com capa metálica e fonte de energia), que o M350 precisa aguentar. |
| **Duas fibras de cores diferentes** (preta e branca) | O sol aquece mais a preta, e essa diferença diminui com o vento. | Passivo e leve. Também corrige o erro de radiação [4]. | Inverter a relação para estimar vento é **proposta nossa**, ainda sem calibração. Depende de haver sol. |
| **Inclinômetros presos à fibra** | Pequenas IMUs em algumas alturas medem o ângulo local do cabo. A forma como o ângulo muda de uma altura para outra depende do arrasto naquele trecho, que é proporcional a v². | Mecanicamente simples. | Cada sensor acrescenta peso e arrasto. Resolução vertical limitada ao número de sensores. |

**Um caminho que não funciona:** medir a curvatura da fibra pelo comprimento (quanto
de fibra sobra no ar além da altura do drone). Com 5° de inclinação, o comprimento
extra é de só ~0,4 m (106,7 m × (1/cos 5° − 1)), abaixo da resolução do DTS.

### 3. Outros pontos

- **O CSV bruto do DTS** continua sendo o primeiro passo. Ele destrava os gráficos 3,
  4 e 7.
- **Repetir o ensaio** em outros horários (manhã, tarde) e com outros ventos, para
  ter amostras independentes da correlação vento × temperatura.
- **Corrigir o aquecimento da fibra pelo sol** [4]. As fibras de cores diferentes
  descritas acima ajudam nisso.

## Próximos passos

**Prioridade alta**

- [ ] Obter o **CSV bruto do DTS** e refazer os gráficos 3, 4 e 7 sem a extração pela
      imagem.
- [ ] Fazer um **voo de referência sem fibra**, com os mesmos degraus de subida.
- [ ] **Calibrar a inclinação contra um anemômetro**, pairando ao lado de uma torre ou
      de um sônico [6, 9].

**Prioridade média**

- [ ] Registrar a **posição do carretel** e medir a **tração da fibra** com uma célula
      de carga.
- [ ] Montar o **modelo de cabo** (arrasto e peso da fibra) e corrigir o perfil de
      vento.
- [ ] Repetir o ensaio em outros horários e condições de vento.

**Exploratório**

- [ ] Testar **fibra aquecida (AHFO)** [15, 16] para medir o vento ao longo da fibra.
- [ ] Testar **duas fibras de cores diferentes** para corrigir a radiação e estimar o
      vento.
- [ ] Avaliar **inclinômetros presos à fibra** em algumas alturas.

---

## Referências

**DTS em fibra óptica na atmosfera**

1. Higgins, C. W., Wing, M. G., Kelley, J., Sayde, C., Burnett, J., & Holmes, H. A.
   (2018). A high resolution measurement of the morning ABL transition using
   distributed temperature sensing and an unmanned aircraft system. *Environmental
   Fluid Mechanics*, 18(3), 683–693. https://doi.org/10.1007/s10652-017-9569-1
2. Thomas, C. K., Kennedy, A. M., Selker, J. S., Moretti, A., Schroth, M. H.,
   Smoot, A. R., Tufillaro, N. B., & Zeeman, M. J. (2012). High-resolution fibre-optic
   temperature sensing: a new tool to study the two-dimensional structure of
   atmospheric surface-layer flow. *Boundary-Layer Meteorology*, 142, 177–192.
   https://doi.org/10.1007/s10546-011-9672-7
3. Keller, C. A., Huwald, H., Vollmer, M. K., Wenger, A., Hill, M., Parlange, M. B.,
   & Reimann, S. (2011). Fiber optic distributed temperature sensing for the
   determination of the nocturnal atmospheric boundary layer height. *Atmospheric
   Measurement Techniques*, 4, 143–149. https://doi.org/10.5194/amt-4-143-2011
4. de Jong, S. A. P., Slingerland, J. D., & van de Giesen, N. C. (2015). Fiber optic
   distributed temperature sensing for the determination of air temperature.
   *Atmospheric Measurement Techniques*, 8, 335–339.
   https://doi.org/10.5194/amt-8-335-2015

**Vento a partir da atitude de multirrotores**

5. Neumann, P. P., & Bartholmai, M. (2015). Real-time wind estimation on a micro
   unmanned aerial vehicle using its inertial measurement unit. *Sensors and
   Actuators A: Physical*, 235, 300–310. https://doi.org/10.1016/j.sna.2015.09.036
6. Palomaki, R. T., Rose, N. T., van den Bossche, M., Sherman, T. J., &
   De Wekker, S. F. J. (2017). Wind estimation in the lower atmosphere using
   multirotor aircraft. *Journal of Atmospheric and Oceanic Technology*, 34(5),
   1183–1191. https://doi.org/10.1175/JTECH-D-16-0177.1
7. González-Rocha, J., Woolsey, C. A., Sultan, C., & De Wekker, S. F. J. (2019).
   Sensing wind from quadrotor motion. *Journal of Guidance, Control, and Dynamics*,
   42(4), 836–852. https://doi.org/10.2514/1.G003542
8. González-Rocha, J., De Wekker, S. F. J., Ross, S. D., & Woolsey, C. A. (2020).
   Wind profiling in the lower atmosphere from wind-induced perturbations to
   multirotor UAS. *Sensors*, 20(5), 1341. https://doi.org/10.3390/s20051341
9. Wetz, T., Wildmann, N., & Beyrich, F. (2021). Distributed wind measurements with
   multiple quadrotor unmanned aerial vehicles in the atmospheric boundary layer.
   *Atmospheric Measurement Techniques*, 14, 3795–3814.
   https://doi.org/10.5194/amt-14-3795-2021
10. Abichandani, P., Lobo, D., Ford, G., Bucci, D., & Kam, M. (2020). Wind
    measurement and simulation techniques in multi-rotor small unmanned aerial
    vehicles. *IEEE Access*, 8, 54910–54927.
    https://doi.org/10.1109/ACCESS.2020.2977693

**Camada limite e perfil de vento**

11. Stull, R. B. (1988). *An Introduction to Boundary Layer Meteorology*. Kluwer
    Academic Publishers. https://doi.org/10.1007/978-94-009-3027-8
12. Peterson, E. W., & Hennessey, J. P. (1978). On the use of power laws for
    estimates of wind power potential. *Journal of Applied Meteorology*, 17(3),
    390–394. https://doi.org/10.1175/1520-0450(1978)017<0390:OTUOPL>2.0.CO;2

**Dados e ferramentas**

13. Vauvillier, L. *dji-log-parser* (v0.5.7). https://github.com/lvauvillier/dji-log-parser
14. INMET, Instituto Nacional de Meteorologia. Estação automática A711, São Carlos-SP,
    dados horários de 19/11/2026. https://tempo.inmet.gov.br

**Vento medido pela própria fibra**

15. Sayde, C., Thomas, C. K., Wagner, J., & Selker, J. (2015). High-resolution wind
    speed measurements using actively heated fiber optics. *Geophysical Research
    Letters*, 42, 10064–10073. https://doi.org/10.1002/2015GL066729
16. van Ramshorst, J. G. V., et al. (2020). Revisiting wind speed measurements using actively
    heated fiber optics: a wind tunnel study. *Atmospheric Measurement Techniques*,
    13, 5423–5439. https://doi.org/10.5194/amt-13-5423-2020

---

*Gráficos gerados por [`analise/graficos_drone_dts.py`](analise/graficos_drone_dts.py).
Veja o [README](README.md) para reproduzir.*
