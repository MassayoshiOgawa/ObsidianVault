---
tipo: handoff
status: ativo
verificacao: parcial (Studio e Git conferidos em 2026-12-14; o Studio é a verdade se divergir)
projeto: Base Invaders
numero: 6
criado: 2026-12-14
atualizado: 2026-12-14
resumo: Parte 2 do handoff nº 6 (só o que vale agora): como trabalhar, onde está o código, regras fixas, receitas e armadilhas de teste do combate e da construção
tags: [roblox, handoff, continuidade, base-invaders, técnico]
---
# Handoff nº 6 · parte 2: detalhes técnicos · Base Invaders

Parte 1 (leia primeiro): [[14 - Projetos/Base Invaders/Handoff/Handoff]]. **Esta parte só tem o que vale AGORA** e é reescrita inteira a cada handoff; as versões anteriores (mapa antigo da construção, receitas de 2026-12-11 e 12) estão em `Handoff/Histórico/` e **não precisam ser lidas**. O código é descrito no Vault, não aqui: [[14 - Projetos/Base Invaders/Sistemas/Mapa de Código]] e os `Mapa de Código - <Área>`.

## 1. Como trabalhar (combinado com o usuário)
1. `vault inicio`; `list_roblox_studios` (o `studio_id` muda); `git status` do Vault. Responder em 3 a 4 linhas: onde estamos, o que falta o usuário fazer, o próximo passo.
2. Implementar: skill `roblox-implementar-testar` (perguntar só o não dito, implementar em Edit, testar no Play, limpar, registrar). Studio: skill `roblox-economia-studio` (`ler.luau`). Registrar: skill `vault-roblox`.
3. Lista de tarefas e `wrap_up` no fim de cada turno (regra do app); mensagem final em português, completa.
4. O usuário sai e volta por limite de uso; pode pedir "faça o handoff" a qualquer hora ([[00 - Guias/09 - Protocolo de Handoff]]).

## 2. Lugares
"Invasores da Base" (placeId `78887852201083`) e Lobby (placeId `104096778273519`), universo `10784126123`. R6 pelo Studio (nunca por script). Plataforma de construção `Workspace.Small`, topo y = 2. Vitrine de Modelos: toda criação nova vai em cima dela.

## 3. Combate (o que mudou neste handoff)
- **Código:** `StarterPlayerScripts/CombatClient`, `ServerScriptService/CombatServer`, `ReplicatedStorage/Combat` (`CombatConfig`, `Weapons/Pistol` e `Rifle`, `Lib/*`). Tudo em [[14 - Projetos/Base Invaders/Sistemas/Combate/Mapa de Código - Combate]]; receitas em [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Como Fazer (Procedimento)]].
- **Mira:** `CombatConfig.AimMode` = `"Circle"` (hoje) ou `"Dot"` (bolinha roxa guardada: [[14 - Projetos/Base Invaders/Sistemas/Combate/Combate - Modo Bolinha Roxa (Guardado)]]). Remoto `Fire(origin, dir, part?)`: a parte vem só no modo círculo e o servidor aponta para a SUA cópia (braços e pernas só são posados nos clientes).
- **Teste sem partida:** no Play, tecla **Y** (pistola) ou **H** (rifle); `MatchDirty = true` por `execute_luau` Server; ao terminar, atributos de teste `nil` em Edit (`CombatTest`, `TestStartNow`, `TestKeepMatchOpen`, `TestMatchSeconds`, `MatchDirty`, `MatchPlaying`, `BaseTestActive`).

## 4. Regras de jogo fixas (não reabrir)
Medidas em múltiplos de 4 (cada item tem a grade) · blocos ancorados · sem z-fighting · PC e celular · **o servidor decide** · valores em um ModuleScript por sistema · ataque em 1ª pessoa travada, 3ª só na construção · texto do jogador em inglês, Vault em português · interface D-069 (cantos retos, cores sólidas).

## 5. Armadilhas de teste (lista completa e atual: [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]])
- `RenderStep` só roda com o Studio em foco: clicar na janela depois de `start_stop_play`.
- Emulador de dispositivo em celular: o mouse simulado não chega ao jogo; restaurar depois. `user_mouse_input`: `moveTo` primeiro, parâmetro `mouse_button`. Para botões de interface, `y − 58`.
- `require` no Cliente é cópia separada do módulo; em Edit pode vir em cache. Editar script só fora do Play (`multi_edit` só em Edit).
- `script_grep` com `(` falha (use `%(`); `Vector3:ToString()` não existe; `;(` logo depois de `else` derruba o script.
- Bonecos de teste são re-clonados ao morrer: buscar `TestDummies/Dummy N` a cada vez. Nunca parar um Play do usuário.

## 6. Ainda não testado
Ver a seção "Estado do Studio e do Git" da parte 1 (2 jogadores, celular, mira livre com mouse real, recarga da pistola vista pelos outros).
