# 🎮 Como jogar

[← Voltar ao README](README.md) · 🇺🇸 [English](../gameplay.md)

## Conteúdo

1. [Bem-vindo ao AmongMC](#1-bem-vindo-ao-amongmc)
2. [Configurações recomendadas](#2-configurações-recomendadas)
3. [Antes de começar](#3-antes-de-começar)
4. [O lobby](#4-o-lobby)
5. [Configurações da partida](#5-configurações-da-partida)
6. [Reuniões e votação](#6-reuniões-e-votação)
7. [Comandos](#7-comandos)
8. [Chat](#8-chat)
9. [Chapéus, níveis e conquistas](#9-chapéus-níveis-e-conquistas)
10. [Entrar ou sair durante uma partida](#10-entrar-ou-sair-durante-uma-partida)
11. [Compatibilidade com a Bedrock Edition](#11-compatibilidade-com-a-bedrock-edition)

---

## 1. Bem-vindo ao AmongMC

O objetivo é simples:

- Os **tripulantes** precisam concluir todas as tasks ou descobrir quem são os impostores antes que seja tarde.
- Os **impostores** devem eliminar a tripulação e impedir que as tasks sejam concluídas, usando sabotagens, mentiras e muita cara de pau.

Durante a partida, preste atenção ao comportamento dos outros jogadores, reporte corpos quando encontrar um e participe das reuniões para discutir e votar. Mas cuidado: acusar a pessoa errada pode custar a partida inteira.

Algumas tasks possuem minigames próprios. Se errar, normalmente basta tentar novamente.

Bom divertimento!

---

## 2. Configurações recomendadas

O AmongMC funciona melhor com alguns ajustes nas configurações do seu Minecraft. Confira a seção que corresponde à sua versão do jogo.

### ☕ Java Edition

- **Se você usa mods de desempenho, como OptiFine ou Sodium, é obrigatório manter a opção Fog (Neblina/Nevoeiro) ATIVADA** (**Configurações → Gráficos → Detalhes**). Com a neblina desativada, partes do mapa podem ficar visíveis quando não deveriam, o que atrapalha a partida.
- Evite usar a maior escala de GUI. Recomenda-se fortemente uma escala intermediária.

### 📱 Bedrock Edition

O minigame foi desenvolvido priorizando a Minecraft Java Edition. É possível jogar na Bedrock Edition, mas alguns recursos podem apresentar pequenas diferenças de comportamento devido às limitações da plataforma (veja [Compatibilidade com a Bedrock Edition](#11-compatibilidade-com-a-bedrock-edition)).

Para ter a melhor experiência, use estas configurações:

**Vídeo**

| Configuração | Valor recomendado |
|--------------|-------------------|
| Opacidade do HUD | 30% a 50% |
| Interface de usuário | Classic |
| Escala da interface | 60% a 80% |

**Controles de toque**

| Configuração | Valor recomendado |
|--------------|-------------------|
| Visibilidade do joystick | Sempre oculto, ou apenas quando em uso |
| Agachar | Segurar botão |

Essas configurações melhoram a compatibilidade com a interface do minigame e deixam a jogabilidade mais confortável.

---

## 3. Antes de começar

Para iniciar uma partida, **ao menos um jogador deve ser operador (OP)** do servidor.

Isso pode ser feito pelo console do servidor com:

```text
op <nickname>
```

### Mudando o idioma

O jogo está disponível em **Inglês** e **Português**. Para mudar:

1. Certifique-se de que você é um operador (OP).
2. Clique com o botão direito na **bússola** para abrir as configurações da partida.
3. Na linha **Geral**, clique no **livro** (opção de idioma) até que o idioma desejado seja exibido.

---

## 4. O lobby

Ao entrar no servidor, todos os jogadores aparecem no lobby.

Na barra de atalhos (hotbar), você tem itens para personalizar seu personagem:

- 🎨 **Escolher cor**
- 👒 **Escolher chapéu**
- 🏆 **Conquistas** (um livro)

Jogadores operadores também recebem uma **bússola**, que abre o menu de configurações da partida.

### Quantidade de jogadores

Uma partida precisa de **4 a 15 jogadores**. O `/start` se recusa a iniciar com menos ou mais que isso. A quantidade recomendada é de **5 a 10 jogadores**.

**Testando sozinho?** Operadores podem digitar `/debugmode` para ligar o modo de debug: os limites de jogadores são ignorados e o jogo nunca termina sozinho. Digite de novo para desligar.

---

## 5. Configurações da partida

Os operadores abrem o menu de configurações clicando com o botão direito na **bússola** ou digitando `/config`. Praticamente todos os aspectos do jogo podem ser configurados ali, e os nomes das configurações são autoexplicativos. O menu é organizado em linhas:

| Linha | O que controla |
|-------|----------------|
| **Geral** | Número de impostores, tasks por jogador, velocidade, tasks dinâmicas, barra de tasks, idioma e mais |
| **Impostores** | Cooldowns de kill, alcance do kill e como os impostores se conhecem |
| **Reuniões** | Limite de reuniões, cooldowns, duração da reunião, votos anônimos e revelar quem foi expulso |
| **Sabotagem** | Cooldowns das sabotagens e o tempo limite de cada uma |

Clique com o botão esquerdo ou direito em uma configuração para aumentar ou diminuir o valor. O placar do lobby mostra as configurações mais importantes de relance.

> **Importante:** apenas um jogador deve editar as configurações por vez. Alterações simultâneas podem causar comportamentos inesperados.

### Duração da reunião

Define quanto tempo dura uma reunião.

- Vai de **30 a 300 segundos**, em passos de **30 segundos**.
- Passar de 300 ou ficar abaixo de 30 muda para **Desativado**. Quando desativada, a reunião só termina quando **todos votarem**, não importa quanto tempo leve.
- Com um limite de tempo definido, a reunião termina assim que todos votarem **ou** o tempo acabar.
- **Quem não votou até o tempo acabar não conta como skip.** O voto simplesmente não conta para nada.

Durante as reuniões, o placar mostra o tempo restante, quantos jogadores estão vivos e quantos já votaram. Os impostores também veem essas informações.

### Impostores se conhecem

Define o que os impostores sabem uns dos outros e se eles têm um chat privado:

| Opção | O que significa |
|-------|-----------------|
| **Não** | Os impostores não sabem quem são os outros impostores |
| **Sim, sem chat** | Os impostores se conhecem, mas não têm chat privado |
| **Com chat em reuniões** | Os impostores se conhecem e podem usar o chat privado durante as reuniões |
| **Com chat sempre** | Os impostores se conhecem e podem usar o chat privado o tempo todo |

Se houver **apenas um impostor**, essa configuração (e qualquer outra que dependa de mais de um impostor) fica oculta no menu e no placar.

---

## 6. Reuniões e votação

Uma reunião começa quando um jogador **reporta um corpo** ou **convoca uma reunião de emergência**. Durante a reunião, todos se reúnem, discutem e votam em quem expulsar, ou pulam a votação.

- Abra o menu de votação clicando com o botão direito no **livro** da sua hotbar, ou digitando `/votar`.
- Fantasmas não podem votar.
- Dependendo das configurações, os votos podem ser anônimos e o papel do jogador expulso pode ser revelado.
- Os jogadores podem conversar normalmente durante as reuniões. Veja [Chat](#8-chat).

---

## 7. Comandos

### Apenas operadores

| Comando | O que faz |
|---------|-----------|
| `/comecar` | Inicia uma nova partida |
| `/parar` | Encerra a partida atual |
| `/config` | Abre o menu de configurações da partida |

> **Atenção:** cuidado para não digitar `/stop` por engano... esse comando encerra o **servidor inteiro**. Cometi esse erro umas 20 vezes durante o desenvolvimento, espero que você não caia nessa também.

### Comandos de jogadores

| Comando | O que faz |
|---------|-----------|
| `/all <mensagem>` | Envia uma mensagem global para todos os jogadores durante uma partida |
| `/imp <mensagem>` | Envia uma mensagem no chat dos impostores (**apenas impostores**) |
| `/votar` | Abre o menu de votação durante uma reunião |
| `/chapeu` | Abre o menu de seleção de chapéus |
| `/cor` | Abre o menu de seleção de cores |
| `/conquistas` | Abre o menu de conquistas |

> Os comandos funcionam em inglês e em português, independentemente do idioma escolhido para o jogo.

---

## 8. Chat

O chat se adapta ao estado do jogo e ao status do jogador.

| Estado do jogo | Jogadores vivos | Jogadores mortos (fantasmas) |
|----------------|-----------------|------------------------------|
| **Lobby** | Chat normal ✅ | - |
| **Reunião** | Chat normal ✅ | Chat normal ✅ (com `/all`) e chat fantasma (padrão) |
| **Em jogo (gameplay)** | **Bloqueado** ❌. Use `/all` | Chat normal ✅ (com `/all`) e chat fantasma (padrão) |

**Comportamentos principais:**

- Quando vivo durante o jogo, digitar no chat mostra um lembrete: *"Você não pode conversar enquanto vivo durante o jogo. Use /all para falar com todos."*
- Fantasmas têm uma tag **[Morto]** ao lado do nome.
- As mensagens `/all` recebem o prefixo **[Todos]** (vivos) ou **[Todos - Morto]** (fantasmas).
- Os nomes no chat usam a cor de cada jogador.
- No lobby e no fim da partida, o `/all` não é necessário.

### 🕵️ Chat dos impostores

Quando a configuração **Impostores se conhecem** permite, os impostores têm um chat privado que só os outros impostores conseguem ler.

- Use `/imp <mensagem>` para falar nele. Apenas impostores podem usar esse comando.
- **Com chat em reuniões:** o chat dos impostores só pode ser usado durante as reuniões.
- **Com chat sempre:** o chat dos impostores pode ser usado a qualquer momento. Com a partida em andamento, **o que o impostor digitar no chat normal vai para o chat dos impostores**. Use `/all` para falar com todos.
- **Fantasmas podem ler todos os chats, inclusive o dos impostores, mas não podem falar nele.**
- As mensagens têm a tag **[Impostor]**.
- O chat dos impostores fica desativado quando há apenas um impostor.

---

## 9. Chapéus, níveis e conquistas

### Conquistas e XP

Complete conquistas para ganhar **XP**. Abra o menu de conquistas com `/conquistas` ou com o livro da sua hotbar.

Existem alguns tipos de conquistas:

- **Contador:** repita uma ação várias vezes (ex.: complete 100 tasks)
- **Marco:** alcance um objetivo específico uma vez (ex.: vença 1 partida)
- **Por níveis:** vários níveis com recompensas crescentes (ex.: sabote 5, 25 e 100 vezes)
- **Coleção:** complete um conjunto de objetivos relacionados (ex.: todos os tipos de tasks)
- **Secretas:** ficam escondidas até você desbloqueá-las

Seu **nível** é mostrado na barra de experiência do Minecraft.

### Chapéus

Chapéus são itens cosméticos que aparecem na cabeça do seu personagem. Eles são **desbloqueados ao subir de nível**.

**Como desbloquear chapéus:**

1. **Complete conquistas** para ganhar XP.
2. **Suba de nível** ao atingir o XP necessário para o próximo nível.
3. **Cada nível desbloqueia 1 chapéu aleatório**, entre os 27 disponíveis.

**Escolhendo um chapéu:**

- Use o item **Escolher chapéu** da sua hotbar ou o comando `/hat` (apelido `/chapeu`).
- Chapéus desbloqueados aparecem em **verde**. Chapéus travados aparecem como **barreiras vermelhas** com "(Travado)".
- O primeiro slot é o **capacete colorido** (a cor do seu jogador), e o segundo é **sem chapéu**.

---

## 10. Entrar ou sair durante uma partida

O AmongMC lida com jogadores que entram ou saem durante uma partida:

- Se um jogador entrar sem ter participado desde o início, ele entra como **espectador**. Ele só assiste e não afeta o jogo de nenhuma forma.
- Se um jogador que fazia parte da partida sair e voltar **durante a mesma partida** (e ela ainda não estiver encerrando), tudo é mantido como estava: mesmo papel, mesmas tasks, mesmo estado vivo ou morto. Se houver uma reunião, ele é levado para a sala de reunião. Caso contrário, continua onde estava.
- Dados de uma partida anterior nunca são restaurados: quem saiu durante outra partida entra na nova como espectador.
- **A partida nunca espera quem saiu.** Só os jogadores online contam para as condições de vitória. Por exemplo, se o último impostor sair, os tripulantes vencem.
- **Voltar uma segunda vez mata.** Sair e voltar uma vez é permitido, mas se o jogador reconectar uma segunda vez na mesma partida e ainda estiver vivo, ele é eliminado. Isso impede que desconexões sejam usadas como vantagem.
- **Sair durante uma votação:** os votos que o jogador tinha recebido são cancelados e quem votou nele é avisado para votar novamente. Se restavam menos de 10 segundos, o tempo volta para 10 segundos. Se o jogador sair durante a ejeção em si, ele continua sendo expulso normalmente.

---

## 11. Compatibilidade com a Bedrock Edition

O AmongMC foi desenvolvido priorizando a **Minecraft Java Edition**.

Jogadores da **Bedrock Edition** podem encontrar algumas limitações devido às diferenças entre as duas versões do Minecraft.

Algumas tasks foram propositalmente substituídas por outras mais simples na Bedrock Edition, pois sua execução era excessivamente difícil ou inconsistente nessa plataforma.

Mesmo assim, qualquer bug encontrado deve ser reportado. Veja as [configurações recomendadas para Bedrock](#-bedrock-edition) para ter a melhor experiência.

---

## 🎉 Boa diversão!

Caso encontre bugs, tenha sugestões ou queira contribuir com o projeto, fique à vontade para abrir uma **Issue** no GitHub.

Bom jogo!
