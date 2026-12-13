---
tipo: boas-práticas
status: ativo
verificacao: verificado (aprendido testando no Studio em 2026-12-11)
criado: 2026-12-11
atualizado: 2026-12-12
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

Relacionadas: [[12 - Boas Práticas/Peças Sem Sobreposição (Z-Fighting)]], [[14 - Projetos/Base Invaders/Sistemas/Construção/Construção - Testes e Problemas]]
