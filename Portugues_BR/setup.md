# 🛠️ Guia de instalação

[← Voltar ao README](README.md) · 🇺🇸 [English](../setup.md)

Este guia leva você do zero até um servidor AmongMC funcionando. **Você não precisa ter experiência prévia hospedando servidores de Minecraft**, basta seguir os passos em ordem. Leva cerca de 10 a 15 minutos.

## Conteúdo

1. [O que você vai precisar](#1-o-que-você-vai-precisar)
2. [Baixe o projeto](#2-baixe-o-projeto)
3. [Instale o Server Pack](#3-instale-o-server-pack)
4. [Ajuste a memória (opcional)](#4-ajuste-a-memória-opcional)
5. [Usuários de Linux: um passo extra](#5-usuários-de-linux-um-passo-extra)
6. [Sincronização de voz com o Discord (opcional)](#6-sincronização-de-voz-com-o-discord-opcional)
7. [Inicie o servidor](#7-inicie-o-servidor)
8. [Deixe seus amigos se conectarem](#8-deixe-seus-amigos-se-conectarem)
9. [Solução de problemas](#9-solução-de-problemas)

---

## 1. O que você vai precisar

- Um computador para hospedar o servidor (Windows, Linux ou macOS). Ele precisa ficar ligado enquanto houver gente jogando.
- **Java 25** instalado nesse computador. Você pode baixá-lo gratuitamente em [adoptium.net](https://adoptium.net) (escolha a versão **25**).
- Cerca de **4 GB de RAM livres** para o servidor.
- Conexão com a internet.

> 💡 Você também pode jogar no mesmo computador que hospeda o servidor.

## 2. Baixe o projeto

O jeito mais fácil:

1. Na página do projeto no GitHub, clique no botão verde **Code**.
2. Clique em **Download ZIP**.
3. Extraia o arquivo ZIP em uma pasta de sua preferência (por exemplo, `C:\AmongMC`).

Se você já usa Git, pode clonar o repositório.

## 3. Instale o Server Pack

Abra a pasta que você extraiu e execute o instalador do seu sistema:

- **Windows:** dê dois cliques em `install.bat`
- **Linux / macOS / Git Bash / WSL:** execute `./install.sh` em um terminal

Isso baixa o Paper (o software do servidor) e todos os plugins listados no `plugins.json`. Aguarde até terminar. Pode levar alguns minutos.

> 💡 Se o Windows mostrar o aviso "O Windows protegeu o computador", clique em **Mais informações** → **Executar assim mesmo**.

**Sobre o EULA do Minecraft.** Servidores de Minecraft exigem que você aceite o [EULA da Mojang](https://aka.ms/MinecraftEULA). Você tem duas opções:

- Execute o instalador com `--accept-eula` (por exemplo, `install.bat --accept-eula` em um terminal). Ao fazer isso, você concorda com o EULA.
- Ou execute o instalador normalmente. Ele criará um arquivo chamado `eula.txt`. Abra-o e troque `eula=false` por `eula=true`.

**Se algum plugin falhar na instalação.** Às vezes um plugin não pode ser baixado automaticamente (por exemplo, por causa da proteção do Cloudflare no SpigotMC). Nesse caso:

1. Baixe o plugin manualmente na página oficial dele.
2. Coloque-o na pasta `server/plugins/`, verificando se a versão corresponde à que está no `plugins.json`.
3. Se acreditar que é um bug, abra uma Issue.

## 4. Ajuste a memória (opcional)

**A maioria das pessoas pode pular este passo.** O servidor está configurado para usar **4 GB** de RAM, o que se mostrou suficiente durante os testes.

Se precisar mudar:

1. Abra o arquivo `server/start.bat` (Windows) ou `server/start.sh` (Linux / macOS) com um editor de texto, como o Bloco de Notas.
2. Encontre os valores `-Xms` e `-Xmx` e altere para a quantidade desejada (por exemplo, `-Xms6G -Xmx6G` para 6 GB).

> ⚠️ Use o arquivo **dentro da pasta `server`**. O `start.bat` da pasta raiz do projeto é apenas um atalho.

## 5. Usuários de Linux: um passo extra

O projeto inclui tanto o `start.bat` (Windows) quanto o `start.sh` (Linux / macOS). No Linux, use o `start.sh`.

Além disso, abra o arquivo `server/spigot.yml` e altere a configuração `restart-script` de `start.bat` para `start.sh`, para que o servidor consiga reiniciar corretamente.

## 6. Sincronização de voz com o Discord (opcional)

O AmongMC pode silenciar e liberar o microfone dos jogadores automaticamente em um canal de voz do Discord durante as partidas. **Pule este passo se você não precisar disso.**

Para configurar:

1. Crie um bot no [Discord Developer Portal](https://discord.com/developers/applications) (ou use um já existente). Se você nunca fez isso, uma pesquisa rápida na internet mostra o processo completo, que leva poucos minutos.
2. Convide o bot para o servidor do Discord onde ocorrerão as partidas.
3. Abra o arquivo abaixo com um editor de texto. Como atalho, você pode abri-lo pelo **`DiscordSetup.lnk`**, localizado na pasta raiz do projeto.

   ```text
   server/plugins/Skript/scripts/changeme.sk
   ```

4. Preencha as informações a seguir, **entre aspas**:
   - Token do bot
   - ID do servidor (Guild ID)
   - ID do canal de voz utilizado para as partidas

## 7. Inicie o servidor

Execute `start.bat` (Windows) ou `./start.sh` (Linux / macOS / Git Bash / WSL) a partir da pasta raiz do projeto.

Uma janela de console será aberta. **Mantenha-a aberta**, pois ela é o próprio servidor. Na primeira inicialização, o Paper baixa as bibliotecas necessárias, então pode demorar um pouco mais. Quando aparecer uma mensagem com **`Done`**, o servidor está pronto.

Agora:

1. Abra o Minecraft, vá em **Multijogador** → **Adicionar servidor** e use o endereço `localhost` (se você estiver no mesmo computador do servidor).
2. Torne-se **operador** (OP) digitando isto no console do servidor e pressionando Enter:

   ```text
   op <seu nickname>
   ```

3. Agora você já pode iniciar partidas. Veja o **[gameplay.md](gameplay.md)**.

Para **desligar o servidor com segurança**, digite `stop` no console do servidor.

## 8. Deixe seus amigos se conectarem

Para jogar pela internet, seus amigos precisam de um jeito de alcançar o seu computador. Aqui estão as opções, da mais fácil para a mais difícil.

### Mesma casa ou mesmo Wi-Fi

Todos na mesma rede podem se conectar usando o endereço IP local do computador que hospeda o servidor (por exemplo, `192.168.0.10`). Não precisa de nenhuma configuração extra.

### Pela internet (recomendado: uma VPN)

Um programa de rede privada virtual (VPN) faz todo mundo parecer estar na mesma rede, sem expor o seu computador à internet.

- **[Radmin VPN](https://www.radmin-vpn.com)**: ideal para grupos em que **todos jogam na Java Edition pelo computador**.
- **[ZeroTier](https://www.zerotier.com)**: use quando **houver jogadores na Bedrock Edition**.

A ideia geral é a mesma nos dois:

1. Todos instalam o programa.
2. Quem hospeda cria uma rede, e todos os outros entram nela.
3. Quem hospeda compartilha o endereço IP que o programa de VPN mostra para o computador dele.
4. Os jogadores usam esse IP como endereço do servidor no Minecraft.

### Port forwarding (não recomendado)

Você também pode hospedar usando **port forwarding** no roteador, porém **isso não é recomendado**.

> ⛔ **Nunca abra uma DMZ no seu roteador para hospedar o servidor.** Isso expõe seu computador diretamente à internet e representa um risco sério de segurança.

### Como os jogadores entram

- **Java Edition:** **Multijogador** → **Adicionar servidor** → digite o endereço do servidor seguido por `:` e a porta (`25565` por padrão)
> Exemplo: `192.168.0.10:25565`
- **Bedrock Edition:** **Servidores** → **Adicionar servidor** → digite o endereço do servidor e a porta (`19132` por padrão).

## 9. Solução de problemas

| Problema | O que tentar |
|----------|--------------|
| A janela do servidor fecha na hora | Provavelmente o Java 25 não está instalado ou você tem uma versão mais antiga. Instale o Java 25 em [adoptium.net](https://adoptium.net). Para ver o erro, abra um terminal na pasta do projeto e execute o arquivo de início por lá. |
| "Failed to bind to port" | Já existe outro servidor rodando neste computador. Feche-o e tente de novo. |
| Amigos não conseguem se conectar | Verifique se todos estão na mesma rede da VPN e usando o IP correto. Se o firewall perguntar se deve permitir o Java, permita. |
| Um plugin falhou ao baixar | Baixe-o manualmente (veja o [passo 3](#3-instale-o-server-pack)). |
| O jogo não inicia | O jogador iniciando o jogo precisa ser um operador. Veja o [gameplay.md](gameplay.md). |

---

## 🎉 Pronto!

Seu servidor está pronto. Para aprender as mecânicas do jogo e conhecer tudo o que foi implementado, leia o **[gameplay.md](gameplay.md)**.
