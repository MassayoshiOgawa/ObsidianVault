---
tipo: checklist
resumo: {{uma linha: do que trata esta nota}}
tags: [roblox, revisão]
---
# Revisão: {{title}}

## UI
- [ ] Todo elemento tem UIAspectRatioConstraint
- [ ] Size de todo elemento é só Scale (Offset = 0)
- [ ] AnchorPoint (0.5, 0.5) onde o elemento é centralizado
- [ ] Testado em celular, tablet e PC (Device Simulator)
- ver [[03 - Interface (UI)/Regra de Ouro - Responsividade Mobile]]

## Código e geral
- [ ] Nomes de instâncias seguem a convenção (ver [[12 - Boas Práticas/Convenções de Nomes]])
- [ ] Scripts no lugar certo (server, client, ModuleScript)
- [ ] Nenhuma lógica crítica no cliente
- [ ] RemoteEvents validados no servidor
- [ ] Performance verificada no MicroProfiler
- [ ] Dados salvos com DataStore e tratamento de erro
- [ ] Sem `wait()`, `spawn()` ou `delay()` antigos (usar `task`)