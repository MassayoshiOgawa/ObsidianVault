---
tipo: técnica
status: ativo
verificacao: n/a
criado: 2026-12-23
atualizado: 2026-12-31
resumo: Funções Luau prontas para medir fps, placa de vídeo, travadas e ordem de desenho no Studio, com o roteiro da prova antes x agora em Plays novos (D-249)
tags: [roblox, tecnica]
---
# Kit de Medição de FPS (Luau)

Conjunto de funções que eu uso para medir o fps do Base Invaders (D-249). O usuário pede uma rodada de otimização de tempos em tempos: usar estes arquivos em vez de escrever de novo. Método e lições: [[Medir FPS no Studio (Método e Lições)]]. O que já foi feito: [[Sistema - Otimização Automática]].

## Como usar
1. **Memória do Windows primeiro:** `Get-Process dwm` no PowerShell. Acima de 1 GB é vazamento: reiniciar o PC antes de medir.
2. Modo Edit: criar `ReplicatedStorage/TEMP_KIT` (ModuleScript) com o `kit_fps_cliente.luau` da pasta `10 - Performance/Ferramentas` (ver "Versão da D-271" abaixo). **Apagar no fim**, antes do Ctrl+S do usuário.
3. Começar o Play. Servidor: `return require(game.ReplicatedStorage.TEMP_KIT).server()`. Cliente: `_G.P = require(game.ReplicatedStorage.TEMP_KIT) return _G.P.match()`.
4. Medir pelo `execute_luau` do Cliente. Um LocalScript comum não pode trocar a qualidade gráfica.
5. **Diferença pequena (menos de 2 ms):** janelas curtas e muitas voltas, `P.par(a, b, 40, 0.2, 0.3)`: erro de 0,3 ms em 40 segundos. Com 12 pares de 0,8 s o erro foi de 1 ms e não decidia nada.
6. No fim: `P.cam(nil)`, `P.q(1)`, parar o Play, apagar `TEMP_KIT` e o resto que for `TEMP_` ou `TESTE_`.

As câmeras de `P.views` valem para a base que o usuário tinha em 2026-12-23 (131 itens). Se a base mudar, conferir com uma captura.

## Prova antes x agora (Plays novos)
Trocar peças no meio do Play muda a ordem em que o motor desenha e engana a medida. O certo é um Play novo para cada medida:
1. `ServerScriptService/TEMP_SERVIDOR` (Script, só se `RunService:IsStudio()`): lê o atributo `TESTE_VARIANTE` do `ReplicatedStorage`. Se for `antes`, troca no primeiro instante as peças e os scripts de cliente pelas cópias `*_antes` guardadas em `ServerStorage/OldTemplates_Backup` (o jogador ainda não entrou). Depois espera a base carregar (mais de 100 itens em `PlacedItems`), chama `server()` do kit e grava `TESTE_PRONTO = true`.
2. Para cada Play: gravar a variante em Edit, começar, `P.prova({ 21, 10 }, 3)` no Cliente, parar.
3. Ordem **A B B A B A A B**: o notebook esquenta e a placa vai ficando mais lenta; assim o calor pesa igual nos dois lados.
4. Comparar a média de cada Play, não os quadros soltos.

## Código

Movido para [[10 - Performance/Kit de Medição de FPS - Código da D-249 (Luau)]] em 2026-12-25.

## Script do servidor para a prova

Movido para [[10 - Performance/Kit de Medição de FPS - Código da D-249 (Luau)]] em 2026-12-25.

## Versão da D-271 (arquivos)

Código em `10 - Performance/Ferramentas/`, lista em [[_Índice das Ferramentas de Medição]]. São 49 KB no cliente: colar uma vez por rodada e não reler. As funções foram usadas na D-271 ou na D-249, menos `P.travadas` e `P.fotosDe`: elas juntam o que usei à mão, e nesta forma só a sintaxe foi conferida.

**Objetos temporários (Edit):** `ReplicatedStorage/TEMP_KIT` (ModuleScript), `ServerScriptService/TEMP_SERVIDOR` (Script) e `ServerStorage/TEMP_BASE` (ModuleScript, a base de 131 itens: toda prova usa a mesma, sem tocar no save).

**Abrir o Play já preparado** (Edit; não grava save nenhum):
```lua
_G.play = function(args) args.SaveInMemory = true args.Medir = true task.wait(2)
	task.spawn(function() game:GetService("StudioTestService"):ExecutePlayModeAsync(args) end) end
_G.play({ Antes = true }) -- sem Antes = a versão de agora
```
No cliente, esperar o atributo `TESTE_PRONTO` do `ReplicatedStorage`, `_G.P = require(...TEMP_KIT)`, `P.match()`, `P.prende()` e medir.
- **`Antes = true`** põe de volta tudo o que tem cópia `*_D271_before` com o atributo `Alvo` (o caminho do script). Rodada nova: trocar o sufixo e a lista de módulos novos no `TEMP_SERVIDOR`.
- Outros argumentos: `Sem = {"Modulo"}`, `SemLocais = {"SkyClouds"}` (fotos sem nuvens), `Troca = {Script = "CopiaNoServerStorage"}`, `Base = false`, `MapaAntigo`. `Multi` não: ver [[Testar no Studio (Dicas e Armadilhas)]].

**Funções mais úteis**
| Função | Para quê |
|---|---|
| `P.prova({1,10}, 2.6, "A1")`, `P.provaCPU("A1")` | A prova: câmera balançando em 7 vistas; grava linhas `PROVA` no log, que o `tabela_prova.py` compara |
| `P.alterna(nome, liga, desliga, voltas, assenta, seg)` | Liga e desliga no **mesmo** Play: decide quando a tabela da prova parece errada |
| `P.custos(P.grupos(), voltas, espera, mede)` | Tira um grupo de cada vez da cena: quanto custa |
| `P.limite(vista, {1,10,21}, voltas)` | Quanto se ganharia se só o que aparece estivesse na cena |
| `P.scripts(janelas, minimo)`, `P.norma(cf, q, seg)` | Milissegundos por segundo de cada script; linha principal corrigida pela velocidade do processador |
| `P.tropecos()` e `P.tropecosFim()`, `P.travadas(ligado, seg)` | Quadros lentos com o motivo; travadas com o otimizador ligado ou não |
| `P.provaPegadas(seg)`, `P.corte(...)` | Provas de que nada sumiu da tela |
| `P.fotos(nomes, nivel, espera)` | Fotos sem e com o otimizador, para o `comparar_fotos.py` |

## Lições da D-343

- **O `_G.play` precisa do `Seed`**: `args.Seed = HttpService:JSONEncode(_G.sementes)`, que marca o tutorial como feito. Sem ele o Play abre no tutorial e a partida não começa.
- O Studio recusa `http://127.0.0.1`: o kit não pode ser baixado do próprio PC; criar o `TEMP_KIT` pelo `execute_luau`.
- **Rótulos dentro de um script:** `debug.profilebegin("T_nome")` numa cópia (`Troca = {Script = "TEMP_Copia"}`) e `P.scripts` mostra cada pedaço.
- **Muitos desenhos e poucas peças** = desconfiar das telas do mundo (`SurfaceGui`): desligar uma de cada vez e ler `Stats.SceneDrawcallCount`.
- PC ocupado mexe muito no número: uma diferença menor que o erro (±) não conta.
