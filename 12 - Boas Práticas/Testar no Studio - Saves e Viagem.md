---
tipo: boas-práticas
status: ativo
verificacao: verificado (aprendido testando no Studio em 2026-12-11)
criado: 2026-12-31
atualizado: 2027-01-01
resumo: Testar sem tocar nos saves e a viagem entre lugares no Studio
tags: [roblox, boas-práticas, testes, studio]
---
# Testar no Studio - Saves e Viagem

Parte de [[12 - Boas Práticas/Testar no Studio (Dicas e Armadilhas)]] (separada em 2026-12-31 para a nota principal não passar de 16 KB).

## Teste sem tocar em saves e viagem entre lugares (D-288, 2026-12-27)

- **Teste limpo:** no lugar das ilhas, `execute_luau` (Edit) com `task.spawn(function() game:GetService("StudioTestService"):ExecutePlayModeAsync({ SaveInMemory = true }) end)`. O jogador parece novo: saves, validação, moedas e registro do tutorial ficam só na memória (`ServerScriptService/TestMode`). Confira primeiro `ReplicatedStorage:GetAttribute("MemoryMode")`. `Step = "Searching"` vai direto aos alvos de treino e ao bot (`Find` não serve de começo: espera a base validada); `Seed` devolve o que `ServerStorage.MemoryDump:Invoke()` guardou. Um Play comum usa os **saves reais**.
- **O Studio viaja de verdade** entre o lobby e as ilhas durante o Play, e leva junto os argumentos do teste. Cuidado: um Play comum no lobby, seguido de BUILD BASE, abre a base com os saves reais.
- **O destino da viagem vem da nuvem:** é a última versão salva pelo Team Create, que pode estar alguns minutos atrás do que está aberto. Mudou agora e a viagem mostra o comportamento velho? Espere uns 5 minutos e repita.
- **`previous one is still in progress`:** o teste anterior ainda está fechando. Espere 2 a 3 s depois de parar.
- **Esperas:** `sleep` no Bash não segura as chamadas do Studio da mesma mensagem. Espere com `task.wait` dentro de um `execute_luau` (Edit) do mesmo Studio, que também funciona durante o Play.
- **Command Bar:** roda com Ctrl+Enter ou no botão Correr. Colar código abre um aviso de segurança que pede uma frase de confiança: é do usuário, não escrever por ele. Para testar, usar o `execute_luau`.
- **Os dois lugares usam Team Create:** o que é editado vai para o servidor na hora; fechar ou travar o Studio não perde nada. Falta só publicar, que é do usuário.

## Teleporte entre lugares no Studio (2026-12-31)

O Play do lobby viaja de verdade para a base (cópia da nuvem, versão 0). `SaveInMemory` só protege a base (quem lê é o `TestMode` dela); no lobby as escolhas gravam no cofre com prefixo `Studio_`. Ao chegar na base, ligar `MatchDirty` em runtime. Depois de parar um Play, esperar 4 s antes de começar outro.

## Dicas de 2027-01-01

- **Lobby:** comece o Play em memória (`StudioTestService:ExecutePlayModeAsync({SaveInMemory = true})`); o Play comum manda o criador com tutorial para a Base. Base achada na busca viaja de verdade: para só testar a busca, use uma base falsa com mínimo 4 e apague depois.
- **Base:** `Slot = n` e `Seed` (cópia dos saves em JSON) abrem um save escolhido sem tocar no real; `Step = "Find"` começa o tutorial naquele passo.
- `loadstring` só existe no Edit: no servidor do Play use um ModuleScript temporário e apague no fim.
- **Celular emulado:** `StudioDeviceSimulatorService:SetDeviceAsync("samsung_galaxy_a16")`; o clique precisa de +47 no x (área segura), com o y igual ao `AbsolutePosition`. Volte com `StopSimulationAsync()`.
- **Dano e passos sem câmera:** dispare `Combat/Remotes/Fire` mirando num alvo de peças; conte os `AudioPlayer` que tocam clipes `Step`.
