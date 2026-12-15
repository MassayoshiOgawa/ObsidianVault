---
tipo: handoff
status: ativo
verificacao: parcial (Studio e Git conferidos em 2026-12-15; o Studio é a verdade se divergir)
projeto: Base Invaders
numero: 7
criado: 2026-12-15
atualizado: 2026-12-15
resumo: Parte 2 do handoff nº 7 (só o que vale agora): como trabalhar, chaves de configuração novas, onde está o código e armadilhas de teste
tags: [roblox, handoff, continuidade, base-invaders, técnico]
---
# Handoff nº 7 · parte 2: detalhes técnicos · Base Invaders

Parte 1 (leia primeiro): [[14 - Projetos/Base Invaders/Handoff/Handoff]]. **Só o que vale AGORA**; reescrita inteira a cada handoff (as anteriores estão em `Handoff/Histórico/`, não precisam ser lidas). O código é descrito no Vault: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] e os `Mapa de Código - <Área>`.

## 1. Como trabalhar (combinado com o usuário)
1. `vault inicio`; `list_roblox_studios` (o `studio_id` muda); `git status` do Vault. Responder em 3 a 4 linhas: onde estamos, o que falta o usuário fazer, o próximo passo.
2. Implementar: skill `roblox-implementar-testar` (perguntar só o não dito, implementar em Edit, testar no Play, limpar, registrar). Studio: skill `roblox-economia-studio` (`ler.luau`); `script_read` precisa de `should_read_entire_file = false` e `target_file`; `multi_edit` usa `file_path` e `datamodel_type = "Edit"`. Registrar: skill `vault-roblox`.
3. Lista de tarefas e `wrap_up` no fim de cada turno (regra do app); mensagem final em português, completa.

## 2. Lugares
"Invasores da Base" (placeId `78887852201083`) e Lobby (placeId `104096778273519`), universo `10784126123`. R6 pelo Studio. Plataforma de construção `Workspace.Small`, topo y = 2. Vitrine de Modelos: toda criação nova vai em cima dela.

## 3. Chaves de configuração novas (todas reversíveis; nada foi apagado)
| Chave | Valor hoje | Efeito |
|---|---|---|
| `CombatConfig.AimMode` | `"Circle"` | `"Dot"` traz a bolinha roxa de volta |
| `CombatConfig.Aim.FreeAimScale` / `FreeAimLeftScale` | 0.45 / 0.85 | limite da mira livre (1 = como antes) |
| `CombatConfig.TestKey.Everyone` | `true` | todos testam a arma na construção (Y/H, botão WEAPON) |
| `CombatConfig.Sounds.MuteDefaultFootsteps` | `true` | `FootstepMute` deixa o "Running" do Roblox em volume 0 |
| `MatchConfig.StartWeapon` | `""` | partida de mãos vazias (`"Pistol"`/`"Rifle"` entregaria a arma) |
| `BuildConfig.StretchIgnoresPlayers` | `true` | Stretch com jogador no caminho |
| `BuildConfig.BuildJump` | `Enabled=true, MaxJumps=4, Cooldown=0.25` | pulo quádruplo (script `BuildJump`) |
| `SaveConfig.AutosaveEnabled` | `false` | sem gravação automática (só o botão SAVE) |

## 4. Combate em uma olhada
- **Código:** `StarterPlayerScripts/CombatClient`, `ServerScriptService/CombatServer`, `ReplicatedStorage/Combat` (`CombatConfig`, `Weapons/Pistol` e `Rifle`, `Lib/*`: `Hud`, `AimSystem`, `WeaponAnimator`, `BodyPoser`, `CombatInput`...). `ReplicatedStorage/Weapons/WeaponConfig` é só a camada de compatibilidade (lista de armas e papéis) lida por `SaveServer`, `BaseTestServer` e `MatchQueueServer`.
- **Armas:** remoto `Equip(id | nil)` (partida: puxa ou, se já está na mão, guarda; nil guarda); `TestToggle(id)` (construção: igual a Y/H). Botões do celular no `ScreenGui` `CombatPad`, empilhados por `Hud:layout()` acima do `MenuButton`; FIRE fica no `CombatGui` (só no modo Dot).
- **Mira:** remoto `Fire(origin, dir, part?)` com a parte escolhida só no modo círculo; o servidor confere e usa a SUA cópia da parte.

## 5. Armadilhas de teste (lista completa: [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]])
- `RenderStep` só roda com o Studio em foco: clicar na janela depois de `start_stop_play`. Teste: `MatchDirty = true` por `execute_luau` Server; teclas Y/H, 1/2 e Espaço pelo `user_keyboard_input`.
- Tabelas de configuração são **somente leitura** em runtime: não dá para virar uma chave no teste; teste o valor padrão.
- Comentário `--` na mesma linha de outras propriedades de uma tabela engole o resto da linha (foi o que sumiu com os botões do celular).
- Emulador de dispositivo em celular: o mouse simulado não chega ao jogo. `Vector3:ToString()` não existe; `;(` logo depois de `else` derruba o script; `script_grep` com `(` falha.
- Bonecos de teste são re-clonados ao morrer. Nunca parar um Play do usuário.

## 6. Ainda não testado
Lista na parte 1 (2 jogadores, celular real, partida real com mãos vazias, gravação do SAVE, Start Test com pulo e Stretch).
