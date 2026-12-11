---
tipo: boa-prática
seção: boas-práticas
tags: [roblox, mobile, pc, input, arquitetura, isolamento]
status: ativo
verificado-em: 2026-12-10
verificacao: verificado-pelo-usuário
criado: 2026-12-10
atualizado: 2026-12-10
---
# Um sistema, vários dispositivos (mobile e PC sem um quebrar o outro)

Problema comum: ao adaptar um sistema para o celular, o código novo vaza para o PC (ou o contrário) e quebra o que já funcionava. No sistema de construção em grid isso foi resolvido e **confirmado pelo usuário em PC e em mobile**: o mobile funciona e o PC não foi afetado.

## A ideia em uma frase
**Um núcleo compartilhado, um fluxo de entrada por dispositivo, e uma chave única que decide qual fluxo está ativo.** Cada fluxo só mexe no próprio estado.

## Esquema

```
              ┌──────── núcleo compartilhado (não sabe de dispositivo) ────────┐
              │ BuildGrid (grade, canPlace)   BuildState   Build_Server        │
              └──────────────────────────▲──────────────────────────────────────┘
                                          │ chamam
        ┌─────────────────────────────────┴───────────────────────────────┐
  fluxo PC (mouse)                                              fluxo mobile (toque)
  updateDesktop() a cada frame                                  onTap() só em tap válido
  placeAction.Pressed (clique)                                  InputBegan/Changed/Ended (Touch)
  estado próprio: targetCell                                    estado próprio: pendingCell + tapDetector
        └────────────────── chave: isTouchMode() = PreferredInput == Touch ──┘
```

## As 7 técnicas

**1. Uma chave única e consistente.** Uma função decide o modo, usada em todo lugar:
```lua
local function isTouchMode(): boolean
	return UserInputService.PreferredInput == Enum.PreferredInput.Touch
end
```
Use `PreferredInput` (dispositivo que o jogador está usando agora), não `TouchEnabled` (um notebook com tela de toque reporta `true` e cairia no fluxo errado).

**2. Cada handler começa com um guarda do próprio modo.** Cada conexão de evento sai cedo se não for a vez dela:
- Clique do mouse (`placeAction.Pressed`): `if isTouchMode() then return end`
- Toque (`InputBegan`): `if ... not isTouchMode() then return end`; ao fim do tap também confere `isTouchMode()`.
- Atualização por frame: `if isTouchMode() then updateTouch() else updateDesktop() end`

Assim não existe caminho em que o fluxo de toque rode no PC, nem o do mouse no celular.

**3. Estado separado por fluxo.** `targetCell` é só do PC. `pendingCell` e `tapDetector` são só do mobile. Nada de uma variável "meio-termo" usada pelos dois. Quando os dois fluxos pisam na mesma variável, um quebra o outro.

**4. Núcleo sem conhecimento de dispositivo.** `BuildGrid`, `canPlace`, `BuildState` e `Build_Server` não sabem se veio de toque ou de mouse. Recebem uma célula e decidem. Por isso o servidor nem muda ao adicionar um dispositivo, e a regra de construção é uma só.

**5. Coordenadas certas por fonte de entrada.**
- PC: ação `ViewportPosition` do Input Action System, convertida com `Camera:ViewportPointToRay`.
- Toque: `InputObject.Position`, convertida com `Camera:ScreenPointToRay`.
Misturar as duas desloca o alvo (foi o bug original do mobile).

**6. Zerar tudo ao trocar de modo.** Se o jogador conecta um mouse no tablet (ou o contrário), `PreferredInput` muda. Esse evento limpa estados pendentes do fluxo anterior:
```lua
UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(function()
	tapDetector:cancelAll()
	pendingCell = nil
	targetCell = nil
	BuildState.setPointerOverUI(false)
	hideGhost()
end)
```

**7. Lógica de gesto como módulo puro.** `BuildTapDetector` não usa `UserInputService`: recebe `began/moved/ended` e devolve se foi tap. Isso permite testar tap, arrasto, pinça e toque longo com chamadas diretas, sem celular.

## O que deu errado em outras abordagens (e como evitar)
| Armadilha | Consequência | Como este esquema evita |
|-----------|--------------|--------------------------|
| Um handler único de clique tratando mouse e toque | Mobile "herda" a lógica de hover do PC, ou o contrário | Handlers separados com guarda de modo |
| Decidir por `TouchEnabled` | Notebook com toque cai no fluxo errado | `PreferredInput` |
| Variável de estado compartilhada | Mexer no mobile muda o PC | Estado por fluxo |
| Editar o fluxo do PC "de passagem" ao fazer o mobile | Regressão no PC | Fluxo do PC fica como estava; o novo vai ao lado |
| Servidor dependente do dispositivo | Regras duplicadas, divergentes | Servidor só vê `(bloco, célula)` |
| Testar só no dispositivo novo | Regressão passa despercebida | Testar os dois a cada mudança |

## Passo a passo para aplicar em um sistema novo
1. Escreva o núcleo sem pensar em dispositivo (regras, validação, servidor).
2. Faça o fluxo do PC e teste.
3. Crie `isTouchMode()` e ponha o guarda no começo do fluxo do PC.
4. Faça o fluxo de toque ao lado, com estado próprio e guarda de modo (ver [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]]).
5. Ligue o despacho por frame ou por evento usando a chave.
6. Trate a troca de modo (técnica 6).
7. **Regressão:** teste o PC de novo depois de mexer no mobile (e o contrário). Faça isso toda vez.
8. Extraia lógica de gesto para módulo puro e teste com chamadas diretas.

## Quando a engine já resolve o dispositivo
Algumas APIs já tratam PC e celular sozinhas, sem fluxos separados. Exemplo: `Tool.Activated` (clique no PC, toque no celular; arrastar a câmera no celular não ativa). Quando existir uma API assim, **prefira-a** e só crie fluxos separados se precisar de comportamento diferente. Exemplo real: [[06 - Código/Sistema de Combate - Arquitetura Base]] (confirmado pelo usuário).

## Gamepad
O mesmo esquema serve para um terceiro fluxo: `PreferredInput == Gamepad` ganha o próprio guarda, estado e handlers. Não foi implementado no sistema de construção ainda.

Exemplo real: [[02 - Construção/Sistema de Construção em Grid]]
Relacionados: [[12 - Boas Práticas/Mobile - Input por Toque em Sistemas Interativos]], [[06 - Código/Input Action System]]