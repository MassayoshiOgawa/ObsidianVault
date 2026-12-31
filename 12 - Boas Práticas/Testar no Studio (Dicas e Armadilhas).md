---
tipo: boas-práticas
status: ativo
verificacao: verificado (aprendido testando no Studio em 2026-12-11)
criado: 2026-12-11
atualizado: 2026-12-30
resumo: Armadilhas ao testar no Studio com as ferramentas MCP: mouse com desvio de 58 px, require separado, captura sem adornos, sintaxe
tags: [roblox, boas-práticas, testes, studio]
---
# Testar no Studio · dicas e armadilhas

Descobertas ao testar o Base Invaders com as ferramentas do Studio (MCP). Leia antes de testar entrada do jogador.

- **Mouse sintético com desvio de 58 px:** `user_mouse_input` usa coordenadas **sem a barra do topo**; o jogo lê `GetMouseLocation` **com** a barra. Para clicar num ponto que a câmera mostra em `WorldToViewportPoint` (x, y), envie **(x, y - 58)**. Para clicar num botão da interface, use `instance_path` começando em `LocalPlayer....` (não `game.Players...`).
- **Clique com tempo:** use `mouseButtonDown`, espera de 100 a 200 ms, `mouseButtonUp`; um clique instantâneo pode não contar como toque. Para arrastar: `moveTo` na alça, `mouseButtonDown`, vários `moveTo` curtos com espera, `mouseButtonUp`.
- **`execute_luau` no Cliente tem cópia própria dos módulos:** `require(BuildState)` dali **não** é o estado real do jogo (aparece `tool = nil` mesmo com a ferramenta equipada). Conferir o resultado por **Instâncias** (interface, `Workspace`, atributos) ou pelo **Servidor**.
- **A captura de tela não desenha `HandleAdornment`** (esferas, setas, anéis); desenha contorno (`Highlight`) e peças. O visual dessas alças só se confere olhando o jogo.
- **A câmera voltada por script é desfeita** pelo `execute_luau` (volta para `Custom`); calcule a posição na tela com a câmera real e clique.
- **Editar script só fora do Play.** Em Play, `script_read` falha; leia `.Source` pelo `execute_luau` no Servidor.
- **Sintaxe Luau:** não comece um comando com `;(` logo depois de `else` ou `then` (erro "Expected identifier"); guarde o objeto numa variável (`local movable: any = item`) e chame o método. Um erro de sintaxe no `BuildServer` derruba **toda** a construção (nada é colocado e o erro aparece só no Console).
- **Play iniciado pelo usuário bloqueia a edição** ("Edit datamodel is not available in Play mode"): não pare o Play dele; peça para ele parar e espere. Eu só paro o Play que eu mesmo iniciei.
- **Câmera durante o Play:** para mirar num alvo no teste, prenda a câmera com `RunService:BindToRenderStep` (prioridade logo depois de `Camera`) e solte no fim; para medir até onde algo funciona, mude um deslocamento em passos e leia o estado da interface (ex.: a cor do anel da mira).
- **Primeira pessoa travada esconde o próprio personagem**: numa captura de fora ele parece invisível; não é bug.
- **Bonecos de teste** (`Workspace/TestDummies`, tag `WeaponDummy`, renascem em 3 s) servem para armas e dano; **apagar antes de publicar**. Para testar sozinho como atacante: atributo `TestOwnerIsAttacker` no `ReplicatedStorage` (desligar antes de jogar de verdade).
- **Ferramentas:** `script_grep` exige `query`; `script_read` por trecho exige a linha final; `screen_capture` funciona em Play e em Edit; avisos de versão do plugin Assistant no console são inofensivos.
- **Depois de testar:** itens colocados em Play somem ao parar; arrume o que criou em Edit (pastas de teste, valores temporários).
- **Proteger o save do usuário (2026-12-12):** o Studio tem acesso às APIs, então o autosave (60 s) e o salvar ao sair gravam no DataStore de verdade (já apagou o save 1 do usuário uma vez). Antes de mudar a base num teste, ligue em runtime no Servidor `ReplicatedStorage:SetAttribute("MatchDirty", true)` (o `SaveServer` não grava com ele); se o teste roda uma partida, a limpeza desliga o atributo, então religue com `GetAttributeChangedSignal("MatchDirty")` até parar o Play. Em Edit, confira que ficou `nil`.
- **Fila sem validar a base de verdade:** em runtime no Servidor, `ServerStorage.BaseValidatedCheck.OnInvoke = function() return _G.__valid end` com `_G.__valid = true`; o `StartMatch` do Cliente começa a busca e `_G.__valid = false` simula "a base mudou" (D-150). Nada vai ao DataStore `BaseValidation`. Partida curta só com o dono defensor: `TestStartNow`, `TestKeepMatchOpen` e `TestMatchSeconds = 12`.
- **Estado e console sem captura (2026-12-12, D-153):** a skill `roblox-economia-studio` traz dois trechos para o `execute_luau` no Play: os atributos do ReplicatedStorage e de cada jogador (com a ferramenta na mão e a mochila) numa linha por jogador, e só os erros e avisos do console, sem repetição. O ajudante `_G.ler` foi testado no Studio em 2026-12-12 (esboço, função, achar, onde; `script_read` 1 a 5000 aceito). Estes trechos de Play ainda não rodaram. Substituem a captura de tela (~1,8 mil tokens) e o `get_console_output` (o log inteiro) quando o que importa é lógica.

- **Combate em primeira pessoa (2026-12-13 e 14):**
  - O `RenderStep` só roda com o Studio em foco: depois de `start_stop_play`, clicar uma vez no jogo (computer-use) antes de testar câmera, viewmodel ou animação.
  - O mouse simulado (MCP ou movimento real) **não gira a câmera** em `LockFirstPerson`: a mira livre se testa no módulo; para olhar para baixo ou para cima, `BindToRenderStep` na prioridade `Camera` trocando só a inclinação (`CFrame.fromOrientation`) por um valor global.
  - Entrada de movimento no PlayerModule novo: `StarterPlayer.PlayerModule.InputContexts.CharacterContext.MoveAction:GetState()` (não existe `PlayerScripts.PlayerModule` nem `GetControls`).
  - **Ver o próprio personagem em 3ª pessoa:** ancorar o `HumanoidRootPart` **no cliente** e `AutoRotate = false`, câmera fixa na prioridade `Last` (zerando o `LocalTransparencyModifier`); sem ancorar, o personagem gira para a câmera ou sai andando sozinho e a captura mostra outra coisa. Desfazer no fim.
  - **Encaixe (mão na arma, arma no peito):** medir a profundidade de cada canto, meio de aresta e centro de cada peça dentro da caixa da outra (`PointToObjectSpace`) e aceitar 0; simular as opções no próprio Play antes de mudar o código. Medir vários quadros em cada situação (parado, **câmera girando rápido**, ADS segurado, tiro, andando, recarga): uma captura ou um quadro só engana (o pente do rifle só batia no braço girando a câmera).
  - **Viewmodel em Edit:** `ViewModel.new(def, boneco)`, `render` com a câmera em `CFrame.new(0, 300, 0)` e `screen_capture` com `camera_position`.
  - Depois de sair de `LockFirstPerson` o Roblox deixa a câmera a 0,5 da cabeça: conferir o zoom (distância câmera-`Focus`) e não só o `CameraMode`.

- **Peça desenhada na câmera empurra o personagem (2026-12-14):** uma peça em `workspace.CurrentCamera` colide com o personagem de verdade se estiver com `CanCollide` verdadeiro, e um `Humanoid` dentro do modelo de enfeite **refaz** isso no `Torso`. Sintoma: andar sozinho olhando para baixo, voar olhando para cima. Teste: com a câmera presa em +-89° (ligação `LookDown`), medir o `HumanoidRootPart.Position` por 2 s; tem que dar 0,00. Correção: `NoCollisionConstraint` entre a peça e cada peça do personagem. Antes de mexer, olhe `CanCollide` de tudo o que está na câmera.

Relacionadas: [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]], [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Testes e Problemas]]

## Combate: mais armadilhas (2026-12-14, D-171 a D-174)
- **Emulador de dispositivo em celular:** com o emulador do Studio em um celular (ex.: iPhone 17 Pro) o mouse simulado NÃO chega ao jogo e aparecem os botões de toque. Para testar mouse, troque para o computador (ícone do laptop na barra do emulador) e **restaure** o que o usuário tinha ao terminar.
- **`user_mouse_input`:** comece sempre com `moveTo` (x, y); o parâmetro do botão é `mouse_button` (`left` ou `right`); para soltar, faça `moveTo` de novo antes do `mouseButtonUp`.
- **Bonecos de teste morrem e são re-clonados:** não guarde a referência; busque `Workspace/TestDummies/Dummy N` a cada quadro na câmera de teste.
- **Tiro conferido no servidor:** um `OnServerEvent` extra no remoto `Fire` por `execute_luau` Server serve de registro (parte, hora) sem mexer no jogo.
- **Medir o tempo até o primeiro tiro:** peça o `workspace:GetServerTimeNow()` no mesmo `execute_luau` do Cliente que muda o alvo e compare com o registro do servidor.
- **Amostrar os braços da primeira pessoa:** `workspace.CurrentCamera.CombatViewModel.Arms` ("Left Arm", "Right Arm") em `RenderStepped`, em coordenadas da câmera, mostra a recarga sem depender de captura de tela.

## Studio travado ou fechado no meio do trabalho (2026-12-23)

- **Nada se perde:** o lugar é de Team Create, então cada edição vai na hora para o servidor do Roblox. Depois de uma queda, abrir o lugar de novo e conferir.
- **Duas janelas do Studio dividem o mesmo navegador interno** (WebView2). Se uma está congelada, a outra congela ao começar o Play. Saída: abrir a segunda com a variável `WEBVIEW2_USER_DATA_FOLDER` apontando para outra pasta.
- **`OutOfMemoryGraphics` no fim do log** (`%LOCALAPPDATA%/Roblox/logs`): faltou memória. Ver o `dwm` (ver [[Medir FPS no Studio (Método e Lições)]]).
- Uma chamada ao Studio travado demora até 30 minutos para dar erro. Antes de uma série longa, conferir `Get-Process RobloxStudioBeta` (coluna `Responding`).

## Studio minimizado e Play preso (2026-12-24)

- Com a janela minimizada o Play não inicia, a captura fica congelada e o pedido fica preso ("Start play hasn't finished yet") mesmo depois de restaurar. Saída: `game:GetService("StudioTestService"):ExecutePlayModeAsync({})` no Edit (dentro de `task.spawn`) e `EndTest("done")` no Server para parar.
- `Character:GetPivot()` devolve a cabeça (1,5 acima do `HumanoidRootPart`): para altura, use o `HumanoidRootPart`.
- Os sons do jogo são `AudioPlayer`, não `Sound`.

## Teste com vários jogadores e câmera (2026-12-25)

- `StudioTestService:ExecuteMultiplayerTestAsync(n, args)` pelo Edit (em `task.spawn`) abre um servidor e `n` jogadores em janelas próprias; levam 40 a 60 s. `list_roblox_studios` mostra um id para cada um; os jogadores aceitam `execute_luau` Client, teclado e mouse; o **servidor não aceita comandos**.
- Para mandar no servidor: `Script` temporário no `ServerScriptService` com um `RemoteFunction`, ligado só se `GetTestArgs()` trouxer a marca. **Apagar no fim.**
- `args = { SaveInMemory = true }` faz o `SaveServer` usar só memória (também em `ExecutePlayModeAsync`). Desde a D-288 vale para os saves, a validação da base, as moedas e o registro do tutorial (`TestMode`); antes era só para os saves. Com vários jogadores os ids são negativos e não atingem o usuário; num Play sozinho o id é o dele: sem `SaveInMemory`, não valide a base nem termine partida.
- Ids dos jogadores são -1, -2, -3. Atacante: `ServerStorage.AttackerArrived:Fire(jogador)` **antes** do `StartMatch` e com ele vivo.
- Fechar tudo: `StudioTestService:EndTest("done")` pelo servidor.
- **Armadilha:** o `execute_luau` devolve, ao terminar, a câmera que havia no começo do comando. Comando que atravessa uma troca de câmera deixa a câmera presa e parece bug. Use um gravador interno (`Heartbeat` numa tabela) e leia depois.
- **Teste de 2 jogadores (`ExecuteMultiplayerTestAsync`) com os dois Studios abertos deixa 0,3 GB de memória livre neste PC** (D-271). Fechar um Studio antes, ou testar no jogo publicado.
- **Atacante sozinho:** disparar `ServerStorage.AttackerArrived` **antes** do `StartMatch`.

## Teste sem tocar em saves e viagem entre lugares (D-288, 2026-12-27)

- **Teste limpo:** no lugar das ilhas, `execute_luau` (Edit) com `task.spawn(function() game:GetService("StudioTestService"):ExecutePlayModeAsync({ SaveInMemory = true }) end)`. O jogador parece novo: saves, validação, moedas e registro do tutorial ficam só na memória (`ServerScriptService/TestMode`). Confira primeiro `ReplicatedStorage:GetAttribute("MemoryMode")`. `Step = "Searching"` vai direto aos alvos de treino e ao bot (`Find` não serve de começo: espera a base validada); `Seed` devolve o que `ServerStorage.MemoryDump:Invoke()` guardou. Um Play comum usa os **saves reais**.
- **O Studio viaja de verdade** entre o lobby e as ilhas durante o Play, e leva junto os argumentos do teste. Cuidado: um Play comum no lobby, seguido de BUILD BASE, abre a base com os saves reais.
- **O destino da viagem vem da nuvem:** é a última versão salva pelo Team Create, que pode estar alguns minutos atrás do que está aberto. Mudou agora e a viagem mostra o comportamento velho? Espere uns 5 minutos e repita.
- **`previous one is still in progress`:** o teste anterior ainda está fechando. Espere 2 a 3 s depois de parar.
- **Esperas:** `sleep` no Bash não segura as chamadas do Studio da mesma mensagem. Espere com `task.wait` dentro de um `execute_luau` (Edit) do mesmo Studio, que também funciona durante o Play.
- **Command Bar:** roda com Ctrl+Enter ou no botão Correr. Colar código abre um aviso de segurança que pede uma frase de confiança: é do usuário, não escrever por ele. Para testar, usar o `execute_luau`.
- **Os dois lugares usam Team Create:** o que é editado vai para o servidor na hora; fechar ou travar o Studio não perde nada. Falta só publicar, que é do usuário.

## Recuperar o que foi apagado de um lugar

- **Janela > Histórico da versão > ⋮ > Abrir cópia local** abre a versão antiga em outra janela, sem restaurar nada; ela aparece em `list_roblox_studios`. Copiar (Ctrl+C) e colar (Ctrl+V, com o foco no cenário) entre as janelas funciona; a colagem vai para perto da câmera: reposicionar pelas medidas lidas na cópia. Fechar a cópia com **Não salvar**.
- `game:GetObjects("rbxassetid://<lugar>&version=N")` **não traz o Workspace**: não serve para procurar modelos do mapa.
- O menu do Studio não aceita clique em segundo plano: precisa do controle da tela.

## Toque no celular simulado

- No Galaxy A16 simulado, o `user_mouse_input` chega **47 pontos à esquerda** do enviado (recorte da tela): envie `x + 47`, mesmo `y` do `AbsolutePosition` do botão. Confira escutando `UserInputService.InputBegan` no Cliente. Um clique sem efeito no celular simulado não prova defeito no jogo.

## Teste com vários jogadores derruba este PC

- `StudioTestService:ExecuteMultiplayerTestAsync(3, ...)` com o lobby e a base já abertos derrubou o driver de vídeo (erro `0x887a0020`) e fechou o Studio de edição. **Não repetir** neste computador sem o usuário pedir e fechar antes o que puder. As edições não se perderam (Team Create). Para reabrir: `RobloxStudioBeta.exe -task EditPlace -placeId <lugar> -universeId <jogo>`.

## Teclas, avisos e câmeras (2026-12-30, D-305)

- Apertar Shift num teste liga o Shift Lock do Roblox e prende o mouse no centro.
- `ProximityPrompt` com tecla `Unknown` engole os cliques dos botões da tela: use uma tecla que ninguém aperta (F15).
- Depois de sair das câmeras a arma volta sozinha; apertar E de novo a guarda (parece defeito, não é).
- `_G.play()` logo depois de parar não começa: espere 3 s.
- `UseBeforeLocal`: módulo lido antes do `local` vira `nil` e só quebra quando a função roda; confira a ordem ao acrescentar um `require`.

## Play com saves na memória e prompts (2026-12-30)

- No Play com `SaveInMemory`, um `GetAsync` feito por fora (`execute_luau`) ainda lê o DataStore **de verdade**: só leia, nunca grave. Para ver o que o jogo guardou na memória, exponha temporariamente a tabela do `TestMode` num `StringValue` e tire depois.
- Prompt de proximidade: a tecla simulada precisa ficar apertada uns 200 ms; para vários, use `prompt:InputHoldBegin()` e `InputHoldEnd()` no Cliente.
- As armadilhas ignoram o dono da base: ligue `TestOwnerIsAttacker` só em runtime.
- O `screen_capture` não desenha o nosso prompt (Reticle, um `CanvasGroup` num `BillboardGui`), mesmo aparecendo para o jogador: para ver o prompt, tire a foto da janela do Studio.
