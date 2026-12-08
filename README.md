# Adaptar criativo → Segredo da Insulina

Você manda um criativo que está funcionando em outra oferta ou nicho e recebe **duas versões prontas** para a nossa oferta de emagrecimento:

- **Versão A (direção criativa):** mantém a história e a emoção, com liberdade para reescrever cenas e detalhes.
- **Versão B (fiel ao original):** o texto original frase a frase, trocando só o necessário (solução, mecanismo, CTA, dor e desejo).

As duas já saem com mecanismo e CTA certos, no tamanho certo (100% a 120% do original), e passam por uma checagem automática de termos proibidos.

---

## Configuração (uma vez só)

1. Entre em **github.com** com a sua conta (crie uma se não tiver).
2. Nesta página, clique no botão verde **Use this template** → **Create a new repository**. Dê um nome (ex.: `adaptar-criativos`) e clique em **Create repository**. Agora você tem a sua cópia.
3. Abra **claude.ai/code** e conecte sua conta do GitHub quando ele pedir.
4. Escolha o repositório que você acabou de criar, comece uma conversa e cole este prompt:

```
Configura e testa tudo pra mim. Roda o checklist de setup do CLAUDE.md e me diz, em linguagem simples, o que está pronto e o que eu preciso clicar pra resolver.
```

O Claude testa a skill, confere se consegue salvar no GitHub, se o relatório vai abrir por link e se a transcrição de vídeo está ligada. Se algo estiver faltando, ele diz exatamente onde clicar.

> Deixe o seu repositório como **Public** se quiser abrir o relatório visual pelo link. Se deixar privado, tudo funciona igual, só o relatório visual não abre pelo link (o resumo no GitHub abre sempre).

### Opcional: mandar vídeo ou áudio em vez de texto
Para o Claude transcrever vídeos sozinho, é preciso uma chave da ElevenLabs. No claude.ai/code, nas configurações do ambiente:
- adicione a variável `ELEVENLABS_API_KEY=sua-chave`
- em acesso à rede, libere `api.elevenlabs.io` (ou escolha acesso total)

Sem isso, é só colar o roteiro em texto. Funciona igual.

---

## Como usar no dia a dia

**Jeito mais fácil:** cole o roteiro na conversa e escreva algo como:

> adapta esse criativo pro nosso produto:
> *(cola o roteiro aqui)*

O Claude devolve:
- o texto da **A** e da **B**, prontos para copiar
- o tamanho de cada uma em relação ao original
- um link para o **relatório de revisão** (compara A, B e original bloco a bloco, com o porquê de cada mudança)
- até 5 perguntas, se tiver algo para você conferir

**Vários de uma vez:** cole todos na mesma mensagem (separados por título) e peça "adapta todos".

**Vídeo:** no seu repositório no GitHub, abra a pasta `criativos` → **Add file** → **Upload files** → envie o vídeo. Depois peça no Claude: "adapta o vídeo X que subi em criativos".

---

## Ensinando a skill (ela aprende com você)

Quando algo não ficou bom, fale normalmente:

> na B você mudou a cena da festa, não pode. cena de história nunca sai.

> aprovei a A, usa ela como gabarito.

O Claude corrige e **anota a regra** para as próximas vezes. Para a regra valer nas próximas conversas:
1. no fim da conversa, clique em **Create PR** (ou "Criar PR")
2. depois clique em **Merge pull request** → **Confirm merge**

Se pular esse passo, a correção fica só naquela conversa.

---

## O que tem aqui (não precisa mexer)

| Pasta | O que é |
|---|---|
| `criativos/` | os roteiros/vídeos que você manda |
| `saida/` | as versões A e B e os relatórios gerados |
| `.claude/skills/adaptar-criativo-emagrecimento/` | a skill: regras, oferta, mecanismo, CTA e o que ela já aprendeu (`references/aprendizados.md`) |
