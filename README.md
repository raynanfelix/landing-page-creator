# Landing Page Creator

Skill em português para criar páginas de vendas ilustradas em diferentes nichos, uma por vez ou em lote. Inclui roteiro de copy, direção de arte, modelo de oferta e gerador de HTML, CSS e JavaScript local.

## Instalação

Com Node.js e npm disponíveis, instale para Claude Code, Codex e OpenCode no seu usuário.

```sh
npx skills add raynanfelix/landing-page-creator -g -a claude-code codex opencode -y
```

Para instalar só em um projeto, execute na raiz dele sem a opção -g. Para escolher apenas um agente, deixe somente o nome desejado após -a. Inicie uma nova sessão do agente após instalar. O instalador é o [skills CLI](https://github.com/vercel-labs/skills). A skill é distribuída por este repositório.

## Uso

> Use landing-page-creator para criar a página de vendas do meu curso de fotografia para iniciantes. Use a marca e as aulas da pasta do projeto. Mostre o curso por dentro, prepare os cinco bônus, diferencie os dois planos e gere a prévia para revisão.

Para lotes, informe a pasta de cada produto e peça uma saída independente por oferta. O gerador requer Python 3.10+ sem dependências externas. A geração de ilustrações depende das ferramentas do agente ou de ativos fornecidos. O site pronto dispensa Node e Python.

Consulte [fluxo da skill](SKILL.md), [modelo de dados](assets/oferta.json), [montagem e comandos](references/montagem.md), [copy](references/venda.md) e [direção de arte](references/arte.md).

A prévia pode conter exemplos de depoimentos identificados como fictícios. O modo final só exibe depoimentos autorizados. Sem relatos, usa demonstrações do produto. Verifique direitos, valores, condições e links antes da publicação.

A fonte Manrope acompanha sua [licença OFL](assets/base/OFL.txt).
