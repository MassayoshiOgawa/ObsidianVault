---
tipo: referência
status: em-desenvolvimento
verificacao: n/a
criado: 2026-12-17
atualizado: 2026-12-17
resumo: O que o usuário deve testar do pacote de 2026-12-17 (D-207 a D-212), item por item, com o que esperar e o que foi ou não testado por mim.
tags: [roblox, referencia, base-invaders]
---
# Checklist de Validação - 2026-12-17

Legenda: ✅ testado por mim no Play (1 jogador, Studio); ⚠️ só em parte; ❌ não testado (precisa de 2 jogadores, celular ou lobby real). Decisões: D-207 (pacote), D-208 (porta de segurança), D-209 (alçapão e SavedModels), D-210 (otimização), D-211 (espectador), D-212 (opções e celular).

## Partida e fim de partida (D-207)
- [ ] ❌ Pop-up de fim de partida dura **5 s** e o atacante (ganhando ou perdendo) vai ao lobby quando a contagem chega a **2 s**. (Fora do Studio.)
- [ ] ❌ Depois da partida a base recarrega, espera **1 s** e o defensor volta ao spawn **sem cair atravessando blocos**.
- [ ] ❌ No começo da partida **todos puxam a pistola** (atacante e defensor).
- [ ] ❌ **Aura azul clara** no diamante, visível por trás das paredes por todos, por **10 s** no começo da partida.
- [ ] ❌ Dano: defensor com atacante, 1 defensor causa **30%** do dano; 2 defensores 25%; 3 ou mais 20% (mínimo). Mais atacantes que defensores: +10% do dano base por atacante a mais.

## Teste da base (D-207)
- [ ] ⚠️ **Start Test** não recarrega o save: as alterações não salvas continuam, a base é validada e a partida usa essa base mesmo sem salvar. (Testei o fluxo do botão até a fila; não rodei um teste completo.)
- [ ] ✅ O botão **Start Match** vira **Start Test** na hora ao colocar ou apagar algo (sem esperar 2 s).
- [ ] ❌ Depois de validar e voltar ao spawn dos atacantes a câmera **sai da primeira pessoa** (zoom out) e o mouse e o scroll funcionam.

## Tiro em estruturas (D-205, D-206, D-207)
- [ ] ❌ A mira em mina e bloco leva **1,25 s** (era 3 s).
- [ ] ❌ Bloco quebrável: farelos **não colidem** com você; depois de 5 s encolhem e ficam transparentes; ~3 s depois somem.

## Porta de segurança (D-208)
- [ ] ✅ Em partida, defensor passa para o outro lado e se afasta 7 studs: o Slider **desliza suave** e fica fechado. Parado em cima ou perto: não fecha.
- [ ] ✅ Fora de partida (ou ao acabar): reabre na hora. Não fecha no teste da base.
- [ ] ❌ Com outros jogadores (atacante parado perto da porta, vários defensores). Visual no mostruário (`Workspace/VitrineNovas`): abrir, conferir o vidro, a moldura fina e as luzes.
- [ ] ✅ Item aparece na aba Utilities, limite 1 na base Small. (Colocar pela UI: ❌ não testei pelo clique.)

## Alçapão e SavedModels (D-209)
- [ ] ✅ Alçapão: colocar na base, **E** abre (90 graus, suave) e fecha; não fecha com alguém em cima. Conferir o visual de perto e como o item aparece na hotbar.
- [ ] ✅ `ReplicatedStorage/SavedModels/EscapeDoors` (8, 5, 2) e `Trapdoors` (3, 4, 6, 7, 10) existem.

## Loja (D-212)
- [ ] ✅ Aba SHOP mostra **NO ITEMS YET** e sem o painel de detalhe. (A frase do pedido veio cortada: P-027.)

## Espectador (D-211)
- [ ] ❌ Morto: o **mouse fica livre**. O espectador vê **igual** ao espectado: câmera, braços com a arma e a skin, círculo branco, bolinha, ponto vermelho, balanço, tremida do tiro, recarga, munição. Trocar de alvo (botão NEXT). (Só testei com pacotes sintéticos: ⚠️ a imagem ficou certa.)
- [ ] ❌ Clarão do cano e cápsula não aparecem para o espectador (limite conhecido, P-034).

## Settings e celular (D-212)
- [ ] ✅ Settings > **AUTOMATIC OPTIMIZATION**: ON por padrão; a seta desliga (volta tudo a ser desenhado na hora).
- [ ] ❌ **PHONE BUILDING** (só no celular): Legacy / Default com as setas. No Default: tocar várias vezes só move o bloco (fica vermelho se não cabe) e **CONFIRM** (ao lado do ROTATE) coloca. No Legacy: tocar de novo coloca.
- [ ] ❌ As opções são salvas e voltam ao entrar de novo (só fora do Studio).

## Otimização automática (D-210)
- [ ] ✅ Ligada por padrão; árvores e arbustos fora da vista somem e voltam ao virar a câmera sem buraco visível (testei contando peças, não olhei a tela virando).
- [ ] ❌ Girar a câmera rápido em volta do mapa: nenhum "buraco" ou pisca visível; trocar para celular de verdade e ver o nível sobe sozinho com fps baixo.
- [ ] ❌ Medir fps com e sem a opção (ainda não medido).
- [ ] Para olhar por dentro: atributo do jogador `OptimizerStats` (Explorer, em Players > você).

## Antes de tudo
- [ ] Ctrl+S nos dois lugares (eu não salvo nem publico).
- [ ] Nenhum commit do Vault foi feito (só quando você mandar).

Relacionados: [[14 - Projetos/Base Invaders/Sistemas/_Índice dos Sistemas]]
