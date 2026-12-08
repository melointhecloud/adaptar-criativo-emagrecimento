---
name: adaptar-criativo-emagrecimento
description: Use when the user sends an ad creative (roteiro .txt, .mp4 or áudio; storytelling, história de IA ou animação) from another offer or niche and asks to adapt it, remodelar, "adaptar pro nosso produto", "trocar a solução", "trocar mecanismo e CTA", "gerar A/B", or to adapt several creatives in batch for the weight-loss (emagrecimento) offer.
---

# Adaptar criativo de outra oferta → nossa oferta (emagrecimento)

Recebe um criativo que funciona em outra oferta ou nicho. Devolve SEMPRE duas versões do mesmo criativo com a nossa oferta (Segredo da Insulina): **A** (direção criativa) e **B** (fiel ao original). Mais um relatório HTML para o copywriter revisar.

**Princípio:** o criativo é esqueleto + história + emoção. Isso fica nas duas versões. Muda de quem é a solução, e a dor e o desejo só o quanto o nicho de origem exigir.

## As duas versões (sempre as duas)
| | **A: direção criativa** | **B: fiel ao original** |
|---|---|---|
| Base | Esqueleto, história e emoção do original | O próprio texto do original, frase a frase |
| Muda | Mecanismo, solução, CTA, dor, desejo, cenas de apoio e detalhes, com liberdade | SÓ universo do nicho que toca a solução, mecanismo, solução, CTA e os trechos de dor e desejo |
| Pode | Reescrever cenas de progressão, tentativas e detalhes; frases novas de reforço; trocar o cenário do nicho de origem | Trocar palavra a palavra o que carrega dor/desejo/universo. Frase nova só onde o esqueleto exige (ex.: dizer por que a dieta falhou) e o mecanismo literal |
| Não pode | Sair do contexto, do storytelling, do esqueleto ou do formato | Reordenar, cortar cena, inventar cena ou detalhe, trocar nomes e eventos |
| Cenário do nicho de origem (ex.: igreja) | Pode trocar | Fica, se não toca a solução |
| Tamanho | 100% a 120% (mire ~110%) | 100% a 120% (mire ~105%) |

B deve ser mais parecida com o original que A (o validador avisa se não for). Se A e B ficarem quase iguais, A não usou a liberdade: reescreva A.

## Nicho de origem (decida antes de escrever)
Leia o criativo e classifique em `diagnostico.nicho`: `origem`, `classificacao`, `ponte_dor`, `ponte_desejo`, `blocos_dor`, `blocos_desejo`.
- **igual ou próximo** (emagrecimento, saúde, bem-estar): adaptações básicas. Dor e desejo quase intactos; ajuste só onde citam o produto ou o universo do original.
- **diferente** (religião, finanças, relacionamento, etc.): use direção criativa para traduzir a dor e o desejo do original para a nossa oferta. Mantenha os EVENTOS da história e traduza o SENTIMENTO (raiva/mágoa → rejeição, corpo que não reconhece; paz/perdão → voltar a se sentir ela mesma). Não pare para perguntar. Sinalize as dúvidas em `perguntas`. Só pare se a história depender de algo que não tem tradução possível (raro): diga por quê e pergunte.

## O que fica e o que muda (nas duas versões)
| Fica | Muda |
|---|---|
| Esqueleto: ordem e função dos blocos | Mecanismo → o nosso (literal) |
| História central, personagens, cenas, sequência emocional | Solução → a nossa (literal) |
| Formato (monólogo/diálogo/narração), tom falado, ritmo | CTA → o nosso (literal) |
| Storytelling visual (animação/IA): marcações de cena | Dor e desejo → conforme o nicho (acima) |

## Entradas
Caminhos abaixo são relativos à raiz do repositório. A skill fica em `.claude/skills/adaptar-criativo-emagrecimento/`; `references/` e `scripts/` citados neste arquivo ficam dentro dela.
- `criativo`, em uma destas formas:
  - **Texto colado no chat** (o mais comum no Claude Code web): salve literal em `criativos/<nome-curto>.txt` antes de tudo e use esse arquivo como original. Nome curto, sem espaços ou acentos (ex.: `biblechat-divorcio`). Se o copywriter não der nome, invente um a partir da história.
  - **.txt, .mp4 ou áudio em `criativos/`** (o copywriter sobe pelo GitHub). Vídeo/áudio: `python3 .claude/skills/adaptar-criativo-emagrecimento/scripts/transcrever.py <arquivo> --saida criativos`. Precisa de `ELEVENLABS_API_KEY` no ambiente e acesso de rede a `api.elevenlabs.io`; se falhar, explique em 1 linha e peça o roteiro colado no chat. A transcrição pode vir cortada ou com nomes errados: complete só o necessário e SINALIZE em `perguntas`.
- `saida`: sempre `saida/` na raiz do repositório.
Nossa oferta: `references/oferta.md`. Mecanismo, solução e CTA literais: `references/blocos-fixos.md`. Fato que não está em oferta.md não existe: não invente.

## Processo
1. **Leia** `oferta.md`, `blocos-fixos.md`, `aprendizados.md` (correções do copywriter, mandam em tudo menos nas proibições), `esqueleto-referencia.md` e 1 de `criativos-referencia/` do mesmo formato (monólogo: 02/03; diálogo: 01). Se `exemplos/` tiver gabarito parecido, leia 1.
2. **Diagnostique**: nicho (ver acima), fatia, dor, desejo, história (1 frase), formato. Liste `termos_origem` (produto, ingrediente, mecanismo, marca e promessas do original) e `termos_universo` (cenário do nicho de origem que A vai trocar; B pode manter).
3. **Segmente em blocos** pela FUNÇÃO, copiando o texto LITERAL. Marque `tipo`: `manter`, `adaptar` ou `trocar`. Marque quais são blocos de dor e de desejo.
4. **Escreva A**, depois **B** (regras da tabela). Mecanismo, solução e CTA vêm de `blocos-fixos.md`, no MESMO ponto onde o original apresentava os dele, no mesmo formato. Costure só a ponte.
5. **Escreva o JSON** em `<saida>/<criativo>__ab.json` (formato abaixo). Cada bloco leva `porque_A/B` (o que mudou), `raciocinio_A/B` (por que decidi assim) e `duvida_A/B` (o que conferir). Inclua `decisoes` (as 3 a 5 escolhas de maior risco, com `v`: "A", "B" ou "AB") e `perguntas`.
6. **Valide:** `python3 .claude/skills/adaptar-criativo-emagrecimento/scripts/validar.py saida/<criativo>__ab.json --original criativos/<criativo>.txt --saida saida`. ERRO = corrija e rode de novo. Nunca use `--forcar` sem o usuário pedir. Gera `__A.txt`, `__B.txt` e `__AB.md`.
7. **Relatório:** `python3 .claude/skills/adaptar-criativo-emagrecimento/scripts/relatorio.py saida/<criativo>__ab.json --saida saida` gera `__revisao.html` (A/B alternável, diff, raciocínio, campos de revisão). Depois faça commit de `criativos/` e `saida/` e `git push` da branch atual. Monte os links a partir de `git remote get-url origin` (dono/repo) e `git branch --show-current`:
   - Relatório (só funciona se o repositório for público): `https://htmlpreview.github.io/?https://github.com/<dono>/<repo>/blob/<branch>/saida/<criativo>__revisao.html`
   - Resumo legível no GitHub (funciona sempre): `https://github.com/<dono>/<repo>/blob/<branch>/saida/<criativo>__AB.md`
   Se não conseguir descobrir dono/repo ou o push falhar, diga em 1 linha e siga: o texto no chat é a entrega principal.
8. **Entregue** no chat: texto da A, texto da B (cada um num bloco de código, fácil de copiar), tamanho de cada uma em %, diferença entre as duas em 2 linhas, os links do passo 7 e as perguntas abertas (no máximo 5, objetivas). O copywriter não é técnico: nada de jargão de código, sem listar comandos.

## Formato do JSON
```json
{
  "meta": {"titulo": "X adaptado para o Segredo da Insulina", "origem": "X", "criativo": "criativo1"},
  "diagnostico": {
    "fatia": "...", "dor": "...", "desejo": "...", "historia": "1 frase", "formato": "monólogo",
    "nicho": {"origem": "religião", "classificacao": "diferente", "ponte_dor": "raiva → rejeição e corpo", "ponte_desejo": "paz → voltar a ser ela mesma", "blocos_dor": ["B3"], "blocos_desejo": ["B12"]}
  },
  "termos_origem": ["NomeDoApp", "versículo"],
  "termos_universo": ["igreja", "coral"],
  "decisoes": [{"v": "A", "t": "título", "d": "o que decidi", "alt": "alternativa descartada", "risco": "...", "blocos": "B3, B6"}],
  "perguntas": ["pergunta objetiva"],
  "blocos": [
    {"id": "B1", "funcao": "gancho", "tipo": "manter", "original": "texto literal",
     "novo_A": "...", "porque_A": "...", "raciocinio_A": "...", "duvida_A": "...",
     "novo_B": "...", "porque_B": "...", "raciocinio_B": "...", "duvida_B": "..."}
  ]
}
```
`tipo`: `manter` | `adaptar` | `trocar`. Opcional por bloco: `mapa_A`/`mapa_B` (lista de `[no original, na nova, tipo de troca]`) para blocos de várias beats. Os .txt são a junção dos `novo_*`, um parágrafo por bloco. Não escreva os .txt à mão.

## Erros comuns
| Erro | Correção |
|---|---|
| A e B quase iguais | A usa a liberdade criativa; B fica no texto do original. Se não diferem, reescreva A. |
| B reescrevendo livremente | B copia o original frase a frase; muda só o que a tabela permite. |
| Reescrever a história "pra melhorar" | A história é o ativo, nas duas versões. |
| Produto original vazando (nome, ingrediente, promessa) | `termos_origem`; o validador barra. |
| Texto menor que o original | Mínimo 100%. Compense com cena da própria história. |
| Passar de 120% | Corte reforço extra, não cena da história. |
| Inventar fato, credencial ou mecanismo | Só o que está em oferta.md. Números de resultado (kg, dias) são permitidos. |
| Revelar as três coisas ou dar nome/CRM à médica | Proibido (oferta.md). |
| Mudar o CTA "pra ficar natural" | Literal de `blocos-fixos.md`; o validador confere. |
| Mudar formato (monólogo ↔ diálogo) ou o tom | Igual ao original. |
| Tirar cena emocional "pra bater na solução" | Cena de dor fica; a ponte costura. |
| Parar de perguntar demais em nicho diferente | Adapte e sinalize; só pare se não houver tradução possível. |
| Texto "escrito" demais | Fala de gente comum, frases curtas, como o original. |

## Quando o copywriter corrigir ou aprovar
Correção: aplique nas duas versões que couber E registre a regra em `references/aprendizados.md` (porquê + exemplo ruim → bom). Aprovou uma versão como gabarito: copie o JSON para `references/exemplos/` e cite em aprendizados.md. Faça commit e push na hora. Confirme em 1 linha o que registrou e lembre: "para valer nas próximas conversas, clique em **Create PR** e depois **Merge** no GitHub".

## Lote
Poucos (até ~5): um por um nesta conversa, processo completo para cada. Muitos: um subagente por criativo, contexto limpo.
