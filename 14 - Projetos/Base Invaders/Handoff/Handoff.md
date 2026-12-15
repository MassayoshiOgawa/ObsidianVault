---
tipo: handoff
status: ativo
verificacao: parcial (Studio, Git e Vault conferidos em 2026-12-15; o Studio é a verdade se divergir)
projeto: Base Invaders
numero: 7
criado: 2026-12-15
atualizado: 2026-12-15
resumo: Handoff nº 7 do Base Invaders: armas novas substituem as antigas (partida de mãos vazias, teclas 1/2, botões do celular), ajustes da mira livre, passos mudos, Stretch com jogador no caminho, autosave desligado, pulo quádruplo na construção (D-176 a D-185); falta testar com 2 jogadores e no celular
tags: [roblox, handoff, continuidade, base-invaders]
---
# Handoff atual · Base Invaders (nº 7)

> **Se você é uma IA abrindo um chat novo:** leia **só estes dois arquivos** (`vault handoff-ler` imprime os dois): esta nota e a **parte 2** ([[14 - Projetos/Base Invaders/Handoff/Handoff - Detalhes Técnicos]]). **Não leia a pasta `Histórico/`** (handoffs antigos, um arquivo cada; só `vault handoff-ler N` se o usuário pedir). Siga o [[00 - Guias/09 - Protocolo de Handoff]]. **Use o Vault pelo comando `vault`** (skill `vault-roblox`): `vault inicio`, `vault proximo`, `vault buscar`, `vault id D-0xx`, `vault titulos`/`secao`. **Não leia o Vault inteiro.** No Studio, skills `roblox-economia-studio` (cole `ler.luau`) e `roblox-implementar-testar`. **Este handoff é curto de propósito: o detalhe está no Vault.**

## Em uma frase
O combate novo em primeira pessoa (nº 6) agora **substitui de vez o antigo**: a partida começa de mãos vazias, o celular tem botões novos e vários ajustes pequenos foram feitos. Falta **salvar e publicar**, e **testar com 2 jogadores reais e no celular**.

## O que foi feito desde o handoff nº 6 (mais recente primeiro; `vault id D-176 D-185`)
- **D-185 · pulo quádruplo na construção:** `LocalScript` `BuildJump`; pulo normal + 3 no ar, com `BuildConfig.BuildJump`; só sem partida e sem teste da base. Testado com teclado real.
- **D-184 · autosave desligado:** `SaveConfig.AutosaveEnabled = false`; o save só muda no botão SAVE (nem ao sair nem ao fechar o servidor). Ideia ligada: **I-091** (estado da porta, trancada/aberta, entra no save; Start Test e partida carregam o save). **Não implementada.**
- **D-183 · Stretch ignora jogador no caminho:** `BuildConfig.StretchIgnoresPlayers = true`.
- **D-182 · nenhum passo faz barulho:** `LocalScript` `FootstepMute` mantém o som "Running" do Roblox em volume 0; `CombatConfig.Sounds.MuteDefaultFootsteps`; o som próprio `Sounds.Footstep` (vazio) fica guardado para quando só o correr fizer barulho.
- **D-181 / D-180 / D-179 · armas novas no lugar das antigas:** a **partida começa de mãos vazias** (`MatchConfig.StartWeapon = ""`); no PC **1 = pistola, 2 = rifle** e a mesma tecla guarda; na construção, **todos** podem testar (Y/H no PC). **Celular:** botões empilhados acima do MENU (`Hud:layout`, `ScreenGui` `CombatPad`); construção = **WEAPON** (vira **SWITCH** com a arma na mão; rifle, pistola, rifle...) + UNEQUIP, RELOAD, AIM; partida = PISTOL e RIFLE + UNEQUIP, RELOAD, AIM. Os botões tinham sumido por um comentário que engoliu o tamanho (corrigido).
- **D-176 a D-178 · limite da mira livre:** `Aim.FreeAimScale = 0.45` (55% menor) e `Aim.FreeAimLeftScale = 0.85` (mais 15% menos para a esquerda); valem para as duas armas.
- **D-175 · estrutura do handoff:** um atual em 2 partes + pasta `Histórico/` com um arquivo por handoff, em todos os projetos (`vault handoff-ler`, `vault handoff-guardar`).
- **Ideias novas:** I-088 (jogador escolhe mira automática ou tiro livre; no tiro livre só a bolinha vermelha), I-089 (matchmaking não repete adversário até 10 partidas com outros), I-090 (evolução dos blocos hostis, ex.: mina que só aparece de perto), I-091 (acima). **Todas só ideias, não implementar sem pedido.**

## Estado do Studio e do Git
- **Studio:** só o "Invasores da Base" estava aberto ao sair (placeId `78887852201083`, id desta sessão `71327c65-7a32-4b2f-99bb-d9138a4b2651`, **em modo Play** quando listei: não foi o último Play que eu iniciei, então **não pare**). Lobby (placeId `104096778273519`) fechado. Ids mudam: `list_roblox_studios`.
- **O lugar NÃO foi salvo por mim** em nenhuma mudança deste handoff. As mudanças D-176 a D-185 estão no Studio aberto: **o usuário precisa dar Ctrl+S** (e publicar).
- **Vault (Git):** último commit `13f3930` (handoff nº 6 e a estrutura nova); **D-176 a D-185, I-088 a I-091 e este handoff estão SEM commit**. O usuário ainda não pediu commit desta rodada.
- **Não testado:** **2 jogadores reais**, **celular de verdade** (botões empilhados, WEAPON/SWITCH, UNEQUIP, pulo), partida real do início ao fim com mãos vazias e teclas 1/2, **Start Test** com o pulo quádruplo e com o Stretch, gravação real do SAVE sem autosave, tudo da lista do nº 5 (diamante largado, espectador, volta ao Lobby).

## O que o usuário precisa fazer
- **Ctrl+S e publicar os dois lugares.** Antes: remover `Workspace/TestDummies` e conferir que `TestOwnerIsAttacker` está vazio. O Islands precisa de **MaxPlayers ≥ 12**.
- Testar a partida com 2 jogadores e no celular; responder P-026.
- Decidir se quer o commit do Vault desta rodada.

## Perguntas abertas
P-026 (combate) e as de antes: P-004, P-005, P-015, P-022, P-024 e outras (`vault perguntas`).

## Próximo passo imediato
**Publicar os dois lugares e testar a partida com 2 jogadores reais** (tiros entre times, mira em círculo contra jogador de verdade, mãos vazias no início, teclas 1/2, diamante largado, espectador, volta ao Lobby); depois recompensas e vitória do Lobby (Fase 7B). Igual a `vault proximo`.

## Cuidados deste momento
- **Responder em português**; o usuário **dita por microfone** (palavras trocadas: interprete). Texto do jogador em **inglês**; Vault em **português**. Chama a IA de Claude, Cláudia ou Cláudio.
- **Registrar só o que o usuário disse** pelo `vault`, no mesmo dia; `vault auditar` (esperado: 0 achados novos, 2 conhecidos do README). Toda arquitetura e mecânica nova entra no Vault e no Mapa de Código.
- **Nunca salvar nem publicar o lugar**; lembrar Ctrl+S. **Nunca parar um Play do usuário.** **Nunca escrever nem apagar saves do usuário no DataStore ao testar** (`MatchDirty` em runtime). Atributos de teste (`CombatTest`, `TestStartNow`, `TestKeepMatchOpen`, `TestMatchSeconds`, `MatchDirty`, `MatchPlaying`, `BaseTestActive`) devem estar `nil` em Edit ao terminar.
- **Nunca apagar** a bolinha roxa nem o sistema antigo (`ServerStorage/CombatTools/OldWeaponSystem_Backup`); tudo desligado por chave (`AutosaveEnabled`, `MuteDefaultFootsteps`, `StretchIgnoresPlayers`, `AimMode`).
- **Perguntas ao usuário só na hora de implementar** (ele aceita `AskUserQuestion`); ideias só se anotam. O servidor decide; valores em `XConfig`; PC e celular; interface D-069. Criações novas em cima da Vitrine de Modelos. Câmera: 1ª pessoa no ataque, 3ª só na construção.
- **Handoff e commit só quando o usuário pedir** (commit sempre com push). **Handoff = reescrever as duas partes por inteiro, só com o AGORA, e `vault handoff-guardar`.**

## Onde achar cada coisa (não releia, busque)
Decisões: `vault id D-0xx` · roteiro [[14 - Projetos/Base Invaders/05 - Mapa do Projeto]] · combate: `Sistema - Combate em Primeira Pessoa`, `Combate - Como Fazer (Procedimento)`, `Mapa de Código - Combate`, `Combate - Modo Bolinha Roxa (Guardado)` · construção: `Mapa de Código - Construção` · save: `Sistema - Salvar e Carregar Bases` · partida: `Sistema - Partida (Papéis, Timer e Fim)`.
