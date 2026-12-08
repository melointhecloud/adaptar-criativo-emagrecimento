# Adaptar criativos para o Segredo da Insulina

Este repositório serve para UMA coisa: um copywriter manda um criativo de outra oferta ou nicho e recebe duas versões adaptadas para a nossa oferta de emagrecimento (Segredo da Insulina).

- Toda vez que o copywriter mandar um roteiro, vídeo ou áudio, ou pedir para adaptar, remodelar, trocar mecanismo/CTA ou gerar A/B: use a skill `adaptar-criativo-emagrecimento` e siga o processo dela à risca.
- Se ele colar o roteiro direto no chat, isso já é o pedido: comece a adaptar sem perguntar nada antes.
- Quem usa não é técnico. Responda em português, simples, sem jargão de programação e sem mostrar comandos. Faça você mesmo tudo que for técnico (rodar scripts, commit, push).
- Ao final de cada adaptação, e sempre que registrar uma correção em `aprendizados.md`, faça commit e push da branch atual.
- Entradas ficam em `criativos/`, saídas em `saida/`.

## Quando pedirem "configura", "setup" ou "testa se está tudo certo"
Rode este checklist sozinho, sem perguntar, e no fim mostre uma lista simples com ✅ / ❌ e, para cada ❌, o que a pessoa precisa clicar para resolver (em linguagem de leigo).
1. **Skill funciona:** rode `validar.py` e `relatorio.py` (em `.claude/skills/adaptar-criativo-emagrecimento/scripts/`) sobre `references/exemplos/biblechat__ab.json` com `--original criativos/exemplo-biblechat.txt` e `--saida` numa pasta temporária fora do repositório. Precisa terminar com OK.
2. **Consegue salvar no GitHub:** `git remote get-url origin`, `git branch --show-current` e `git push --dry-run origin HEAD`. Se falhar, a pessoa provavelmente abriu o repositório de outra pessoa: peça para criar a própria cópia com **Use this template** (README) e abrir a conversa nela.
3. **Relatório abre por link:** descubra dono/repo pelo remote e rode `curl -s -o /dev/null -w "%{http_code}" https://api.github.com/repos/<dono>/<repo>`. 200 = público (link do relatório funciona). Outro código = privado: avise que só o resumo no GitHub vai abrir; para o relatório visual, deixar o repositório público em Settings → General → Danger Zone → Change visibility.
4. **Transcrição de vídeo (opcional):** veja se `ELEVENLABS_API_KEY` existe (nunca mostre o valor). Se existir, teste `curl -s -o /dev/null -w "%{http_code}" -H "xi-api-key: $ELEVENLABS_API_KEY" https://api.elevenlabs.io/v1/user`. 200 = ok. Sem chave ou sem rede: explique que pode colar o roteiro em texto, ou configurar a chave e liberar `api.elevenlabs.io` nas configurações do ambiente do claude.ai/code.
5. Termine com 1 frase: "Pronto. Para usar, é só colar um roteiro aqui e pedir para adaptar."
