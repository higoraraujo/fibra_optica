# Fibra óptica DTS içada por drone: resumo dos resultados

**Ensaio de 19/11/2026, das 11:35 às 11:54 (São Paulo, UTC−3).**

Um drone DJI Matrice 350 RTK levantou a ponta de uma fibra óptica de 130 m. O DTS
(sensor distribuído de temperatura) mediu a temperatura ao longo de toda a fibra. A
ideia é obter o **perfil vertical de temperatura do ar** e usar a telemetria do
drone (altura, inclinação e direção) como indicador do vento.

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

**O que mostra:** altura, pitch e roll do drone. As faixas coloridas marcam subida
(azul), pairando (cinza) e descida (laranja).

**Principais pontos:**
- A subida foi feita em **11 degraus de ~10 m**. Cada degrau tem 15–20 s parado, o
  que permite medir em cada altura (veja o gráfico 5).
- O drone ficou **~10 min pairando a 106,7 m**.
- O **pitch** chega a cerca de −5° logo depois de 11:41. Depois de ~11:46 ele cai para
  −2 a −3°. Isso indica que o drone precisou de menos força para segurar a posição,
  ou seja, que o vento enfraqueceu.
- O roll ficou pequeno (±1,5°). Quase toda a inclinação está num único eixo.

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
  seca** (−0,98 °C/100 m). Esse perfil super-adiabático é o esperado perto do meio-dia,
  com o solo aquecido e a camada convectiva instável.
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
hipótese física (vento mistura o ar e resfria a fibra) é plausível, mas precisa de
mais ensaios para ser confirmada.

---

## 5. Perfil vertical do vento

![Perfil vertical do vento](graficos/5_perfil_vertical_vento.png)

**O que mostra:** em cada patamar da subida, a inclinação média do drone, convertida
em vento relativo ao topo por v ∝ √(tan θ). As curvas tracejada e pontilhada são leis
de potência de referência (α = 0,10 e 0,25). Dados em
[`graficos/patamares_subida_vento.csv`](graficos/patamares_subida_vento.csv).

**Principais pontos:**
- A inclinação cresce de **0,7° a 11 m** para **5,2° a 106 m**.
- Acima de ~40 m o vento vem consistentemente **de oeste (W)**. Abaixo de 30 m a
  inclinação é pequena demais para definir a direção.
- O ajuste dá **α ≈ 0,41**, acima do típico (0,10–0,25), ou seja, um vento que
  cresce com a altura mais do que o normal.

**Cuidado:** a cada degrau o drone carrega mais fibra. Isso aumenta o arrasto
horizontal e, portanto, a inclinação; a corrente da bateria também sobe, de 9,2 para
14,4 A. Por isso **o α real deve ser menor** do que o ajustado. Para corrigir, é
preciso modelar o arrasto da fibra ou repetir a subida sem fibra.

---

## 6. Rosa do vento (drone × INMET)

![Rosa do vento](graficos/6_rosa_do_vento.png)

**O que mostra:**
- **Pontos:** cada ponto é a média de 5 s com o drone acima de 30 m. O ângulo é a
  direção de onde vem o vento, o raio é a inclinação, e a cor indica o horário.
- **Setas:** médias de cada metade do período pairando.
- **Linhas pretas:** a estação INMET A711 (São Carlos), vento a 10 m.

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
para concluir nada sobre rajadas** até termos o CSV do DTS.

---

## Conclusões

1. **O método funciona.** A fibra içada pelo drone mede um perfil vertical de
   temperatura coerente até ~100 m. O alinhamento entre o drone e o DTS foi confirmado
   no heatmap.
2. **A atmosfera estava instável** (gradiente de −1,8 a −3,5 °C/100 m), como se
   espera perto do meio-dia.
3. **A inclinação do drone funciona como anemômetro qualitativo.** A direção (W)
   concorda com o INMET, e a intensidade acompanha as mudanças de temperatura da
   fibra.
4. **O vento parece controlar a temperatura da fibra no ar** (r = −0,78). Isso ainda
   precisa ser confirmado com os dados brutos e com mais voos.

## Próximos passos

- [ ] Obter o **CSV bruto do DTS** e refazer os gráficos 3, 4 e 7 sem a extração pela
      imagem.
- [ ] Separar o efeito do **arrasto da fibra** do efeito do vento na inclinação, com
      um voo sem fibra ou um modelo de arrasto.
- [ ] Verificar a hipótese de **fibra vertical**, por exemplo com uma foto ou com
      marcadores térmicos ao longo da fibra.
- [ ] Repetir o ensaio em outros horários (manhã, tarde) e em condições de vento
      diferentes.

---

*Gráficos gerados por [`analise/graficos_drone_dts.py`](analise/graficos_drone_dts.py).
Veja o [README](README.md) para reproduzir.*
