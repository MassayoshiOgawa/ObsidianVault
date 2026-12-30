---
tipo: sistema
status: arquivado
verificacao: n/a
criado: 2026-12-24
atualizado: 2026-12-24
resumo: Removido do jogo na D-261; esta nota fica só como registro
tags: [roblox, sistema, base-invaders]
---
# Sistema - Agachar

**Removido do jogo na D-261 (2026-12-24), a pedido do usuário. Nada abaixo existe mais no Studio.**

## O que o usuário pediu (D-255)
**Mudou na D-260:** o vão agora é de 5 studs (seção "Vão de 5 studs e estilos novos").

Passar em buracos de 4 studs de altura agachado; velocidade atual dividida por 2 (junto com mirar e andar); **Ctrl segurando** no PC, botão no celular; pode pular agachado; passos agachado sem som para ninguém; sempre permitido, menos no teste da base.

## Como funciona
- `ReplicatedStorage/Crouch/CrouchConfig`: teclas, `SpeedFactor = 0.5`, `StandHeight = 5.2`, `Lower = 0.75`, `HeadBlock`, `LookDrop`, `Style`, textos CROUCH / STAND.
- `CrouchClient` (StarterPlayerScripts): lê a tecla e o botão `StarterGui/CombatPad/CROUCH`, baixa o corpo pelo `HipHeight` e só levanta se houver espaço em cima.
- `CrouchServer`: recebe `SetCrouch`, liga o atributo `Crouching` e põe o `HeadBlock` invisível na cabeça de cada personagem. No R6 a cabeça não colide, por isso em pé também se passava em 4 studs; com o bloco, em pé o corpo mede 5,2 studs (D-260).
- `CrouchPose`: dobra as pernas, chamado no fim do `BodyPoser`.
- `WalkSpeedServer` multiplica pela metade; `SoundClient` não toca passo de quem tem `Crouching`.

## Escolhas minhas
O botão do celular é de ligar e desligar e some com ferramenta de construção na mão. No teste da base o `HeadBlock` não colide, para as bases já validadas continuarem valendo. Na partida não existe pulo (D-145), então pular agachado só serve na construção.

## Testes (2026-12-24, no Play)

Testado com a tecla Ctrl real: em pé o personagem para na entrada de um túnel de 4 studs; agachado passa; velocidade 16 para 8 e, mirando, 12,8 para 6,4; soltar Ctrl dentro do túnel mantém agachado até sair; pulo agachado sobe 7,5 studs; 0 sons de passo em 32 studs agachado (em pé, 16 sons em 40 studs). **Não testado:** botão CROUCH num celular, dois jogadores (pose e silêncio vistos por outro).

## Travamento e estilos (D-258, 2026-12-24)

- **Degraus:** `CrouchClient.liftNeeded` olha embaixo e 1,1 stud à frente e levanta o corpo (`StepMax`, `StepAhead`, `StepClear`, `StepSpeed` no `CrouchConfig`).
- **Levantar:** `roomAbove` usa `Blockcast`. **Armadilha:** `GetPartBoundsInBox` usa a caixa da peça; as uniões da ilha têm caixas enormes (1.412 de 7.474 pontos davam falso teto; com `Blockcast`, 0).
- **Estilos da D-258:** recusados pelo usuário e trocados na D-260 (cópia em `ServerStorage/OldTemplates_Backup`).
- **Provisório até a escolha:** `Workspace/VitrineAgachar`, `CrouchStyleServer`, `CrouchStyleClient`, atributo `CrouchStyle`. Depois: gravar o número em `CrouchConfig.Style` e remover os três.
- **Testado no Play (sozinho):** subir e descer a placa do spawn a 8 studs/s sem parar; rampa reta, na diagonal e de lado; levantar na área funda; túnel de 4 (continua agachado dentro, levanta fora); 56 trajetos na base iguais em pé e agachado; botão 7 com a tecla E; arma apontando reto nos 10 estilos. **Não testado:** celular, outro jogador vendo, dentro de uma partida.
- **Ponte provisória** (`Bridge` e `BridgeRail` em `VitrineAgachar`): a Vitrine fica a 30 studs da ilha e não havia caminho a pé. Sai junto com os botões.

## Vão de 5 studs e estilos novos (D-260, 2026-12-24)

- **Altura:** em pé 5,2 studs, agachado 4,45. O `HeadBlock` passa 0,2 acima da cabeça; tiro nele conta como cabeça (`CombatClient`).
- **Teclas:** C ou Ctrl, segurando. Ctrl+C continua sendo a cópia da construção. No Studio, usar **C**: Ctrl+W, S, A e D são atalhos dele (causa provável do travamento, não provada). Não testar com Ctrl real: Ctrl+S salva o lugar.
- **Pose:** cada perna tem lugar no chão (`Front`) e inclinação (`Tilt`) próprios, sem ficar presa ao quadril. A da frente fica em pé sobre o peito; a de trás sai do quadril e deita. Andar para trás toca o mesmo passo ao contrário. `Drop + Bob` nunca acima de `LookDrop` (o tronco colide).
- **Estilos:** 1 CLASSIC (padrão, imagem 1), 2 ONE KNEE (imagem 2), 3 STALKER (imagem 3), 4 SOLDIER, 5 TIPTOE, 6 LOW RUN, 7 NINJA, 8 WIDE, 9 GUARD, 10 CREEP. Nos dois últimos as pernas não trocam de lugar.
- **Testado no Play (sozinho, teclas simuladas):** C com S→W, A→D e diagonais a 8 studs/s sem parar; em pé barra no túnel de 5; agachado passa, vira lá dentro, solta a tecla e só levanta fora; agachado barra no de 4; porta de 8 em pé; degraus de 1 e 1,5; pés no chão nos 10 estilos para frente, trás e lado; fuzil na mesma direção em pé e agachado; botão 3 com a tecla E; 0 erros. **Não testado:** Ctrl real no Studio, celular, outro jogador vendo, tiro no `HeadBlock`, partida.

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
