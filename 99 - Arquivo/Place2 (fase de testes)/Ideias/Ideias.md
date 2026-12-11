---
tipo: ideias
status: arquivado
verificacao: n/a
criado: 2026-12-10
atualizado: 2026-12-10
tags: [roblox, ideias, place2]
---
> 📦 **ARQUIVADO (2026-12-10).** Este é o projeto de **testes** `Place2` (fase de estudo). **Não é o jogo Base Invaders**, que é um projeto novo e separado ([[14 - Projetos/Base Invaders/00 - Visão Geral]]). Mantido só como referência de técnicas e sistemas já testados; nada daqui vale para o Base Invaders sem o usuário pedir.

# Ideias · Place2 (testes)

> Regras em [[00 - Guias/06 - Padrão de Ideias]]. **Nunca apague uma ideia**; mude o status.

Legenda: 💡 ideia · 📌 planejada · 🛠️ em andamento · ✅ feita · ⏸️ pausada · ❌ descartada

## Resumo
| ID | Ideia | Status | Registrada | Concluída |
|---|---|---|---|---|
| I-001 | Gerar animações melhores com ferramentas externas | 💡 ideia | 2026-12-10 | |
| I-002 | Refazer a animação do 2º soco | 💡 ideia | 2026-12-10 | |
| I-003 | Remover blocos (clique direito) | 💡 ideia | 2026-12-10 | |
| I-004 | Atalhos de teclado para trocar de bloco | 💡 ideia | 2026-12-10 | |
| I-005 | Fantasma vermelho quando a posição é inválida | 💡 ideia | 2026-12-10 | |
| I-006 | ScrollingFrame na UI para muitos blocos | 💡 ideia | 2026-12-10 | |
| I-007 | Cliente toca a animação do soco (menos atraso) | 💡 ideia | 2026-12-10 | |
| I-008 | Knockback, stun, bloqueio e esquiva | 💡 ideia | 2026-12-10 | |
| I-009 | Som e efeitos no acerto, e feedback de dano | 💡 ideia | 2026-12-10 | |
| I-010 | Hitbox que acompanha o jogador | 💡 ideia | 2026-12-10 | |
| I-011 | Suporte a gamepad no sistema de construção | 💡 ideia | 2026-12-10 | |

## Ideias

### I-001 · Gerar animações melhores com ferramentas externas
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[05 - Animação/Animação com Ferramentas Externas (Plano)]] |

**Descrição:** o usuário pretende conectar softwares externos e instalar skills para a IA gerar animações, porque as atuais são simples.

**Notas:** nenhuma ferramenta escolhida ainda. Quando houver, registrar na nota de plano.

### I-002 · Refazer a animação do 2º soco
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | usuário |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] |

**Descrição:** o usuário achou a segunda animação "um pouco estranha" (disse que não tem problema por enquanto).

**Notas:** depende de I-001 ou de edição manual no Animation Editor. Ao publicar nova versão, atualizar o id em `CombatConfig`.

### I-003 · Remover blocos (clique direito)
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] |

**Descrição:** permitir ao jogador remover blocos colocados. No celular precisa de um gesto/botão próprio.

**Notas:** não pedida pelo usuário.

### I-004 · Atalhos de teclado para trocar de bloco
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]] |

**Descrição:** teclas numéricas selecionam o bloco.

**Notas:** não pedida pelo usuário.

### I-005 · Fantasma vermelho quando a posição é inválida
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Construção em Grid]] |

**Descrição:** hoje o fantasma some quando a célula é inválida; mostrar em vermelho dá feedback do motivo.

**Notas:** o usuário pediu UI só preto e branco; confirmar se vale para o fantasma.

### I-006 · ScrollingFrame na UI para muitos blocos
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Interface de Blocos]] |

**Descrição:** com muitos blocos, a linha de botões não cabe.

**Notas:** não pedida pelo usuário.

### I-007 · Cliente toca a animação do soco (menos atraso)
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] |

**Descrição:** hoje o servidor toca a animação (atraso = ping). Padrão mais responsivo: o cliente toca na hora e o servidor só cria a hitbox.

**Notas:** exige sincronizar o marcador `Hit` entre cliente e servidor.

### I-008 · Knockback, stun, bloqueio e esquiva
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] |

**Descrição:** evoluções naturais do combate simples.

**Notas:** não pedida pelo usuário.

### I-009 · Som e efeitos no acerto, e feedback de dano
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] |

**Descrição:** áudio e partículas ao acertar; números de dano ou barra de vida.

**Notas:** não pedida pelo usuário.

### I-010 · Hitbox que acompanha o jogador
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[99 - Arquivo/Place2 (fase de testes)/Sistemas/Sistema - Combate]] |

**Descrição:** o usuário escolheu hitbox parada; seguir o jogador (como "hitbox dragging" do Forsaken) fica como alternativa para golpes específicos.

**Notas:** decisão D-007 define o padrão atual (parada).

### I-011 · Suporte a gamepad no sistema de construção
| Campo | Valor |
|---|---|
| Status | 💡 ideia |
| Origem | IA (sugestão) |
| Registrada | 2026-12-10 |
| Concluída | |
| Relacionada a | [[12 - Boas Práticas/Um Sistema, Vários Dispositivos (Mobile e PC)]] |

**Descrição:** terceiro fluxo de entrada (`PreferredInput == Gamepad`) com estado e guarda próprios.

**Notas:** não pedida pelo usuário.
