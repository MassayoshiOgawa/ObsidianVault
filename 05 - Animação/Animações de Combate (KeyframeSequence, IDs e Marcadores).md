---
tipo: técnica
seção: 05 - Animação
tags: [roblox, animação, r6, keyframesequence, combate]
status: ativo
verificacao: verificado-no-Studio (2026-12-10); qualidade visual ainda simples
criado: 2026-12-10
atualizado: 2026-12-10
---
# Animações de combate: KeyframeSequence, IDs e marcadores

O que aprendi montando as duas animações de soco (R6) do [[06 - Código/Sistema de Combate - Arquitetura Base]].

## Regra do usuário
Animação **não é movimento por código**. Código só *toca* a animação; o movimento vem de uma animação de verdade (KeyframeSequence/asset publicado).

## Fluxo
1. Criar/editar a `KeyframeSequence` (Animation Editor, ferramenta externa ou script de criação) e guardar em `ReplicatedStorage/Combat/Animations`.
2. **Publicar** (Animation Editor → Save to Roblox) → obtém o AnimationId.
3. Colar `rbxassetid://ID` no campo `AnimationId` do `CombatConfig`.
4. O servidor faz `Animator:LoadAnimation(Animation)` e `track:Play()`.

Fica a KeyframeSequence no jogo como fonte editável; o id publicado é o que realmente toca.

## Limites descobertos (Studio)
- `AnimationClipProvider:RegisterActiveAnimationClip` **só funciona em Play Solo**; no Play normal dá erro. Fora do Play, a animação carrega mas os poses não se aplicam. Por isso o teste real exige **id publicado**.
- `generate_animation` (Studio) gera animação **R15+** e **publica na conta** do usuário. Não serve para rig R6 (a menos que depois se faça outro caminho).
- `PoseEasingStyle` tem: `Linear, Constant, Elastic, Cubic, Bounce, CubicV2` (não existe `Quad`).
- `Keyframe:AddMarker` recebe uma **instância** `KeyframeMarker` (não texto).

## Marcadores como gatilho de gameplay
- `KeyframeMarker` chamado `Hit` no keyframe do pico do golpe.
- Código: `track:GetMarkerReachedSignal("Hit"):Once(release)`.
- Sempre ter um tempo de segurança (`HitTimeout`): se a animação não carregar, o golpe ainda acontece.
- Vantagem: ao trocar/editar a animação, o momento do acerto acompanha.

## Estrutura de poses R6
Hierarquia de `Pose`: `HumanoidRootPart` (weight 0) → `Torso` (= `RootJoint`) → `Right Arm`, `Left Arm`, `Head`, `Right Leg`, `Left Leg`. O CFrame de cada pose é o **Transform do Motor6D** daquela parte.

Eixos úteis (valores do R6 padrão, conferidos nos C0):
| Junta | Rotação Z do Transform equivale a | Sentido |
|---|---|---|
| Right Shoulder / Right Hip | girar em torno do **X do torso** | **+** = braço/perna vai para a **frente** |
| Left Shoulder / Left Hip | girar em torno do **-X do torso** | **−** = vai para a frente |
| RootJoint | girar em torno do **Y do torso** (giro do tronco) | **+** leva o lado direito à frente |
| RootJoint, X | inclinar o tronco | **+** inclina para a frente |

- Frente do personagem = **-Z**.
- Verificar numericamente: `C0 * Transform * C1:Inverse()` dá a posição do membro relativa ao torso (braço D no soco: z ≈ -0.5 = para frente).
- Animação com prioridade `Action` sobrepõe idle/caminhada.

## Qualidade atual e limite honesto
As duas animações foram feitas por script de keyframes simples (poucos poses, só rotações). O usuário avaliou: **simples; a segunda ficou estranha**. É suficiente para treino. Para qualidade de produção usar ferramenta de animação externa (ver [[05 - Animação/Animação com Ferramentas Externas (Plano)]]).

## Dicas para animações melhores (a validar)
- Mais keyframes: antecipação (wind-up) → golpe rápido → recuperação mais lenta.
- Ombros e quadril com movimento secundário (cabeça, tronco, braço de trás).
- Tempo do golpe: pico em ~0.2 s; o hit sai nesse instante.
- Sempre testar em Play com id publicado e olhar o resultado, não só os números.

Relacionados: [[05 - Animação/Rigs e Joints]], [[05 - Animação/Animation Editor]], [[05 - Animação/Animation Graphs]]
