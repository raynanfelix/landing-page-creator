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

## Estrutura de venda

Hero → produto por dentro → bloco opcional do nicho → quatro benefícios → cinco bônus → depoimentos em imagens → planos → garantia confirmada e FAQ.

Leia [as quatro revisões de copy](references/psicologia.md). A pesquisa, a criação dos bônus e a geração das capas são tarefas do agente. O script monta o site com os dados e a mídia produzidos. Nenhum estilo de ilustração é obrigatório.

A seção de depoimentos sempre fica entre bônus e planos. Insira capturas reais autorizadas conforme o [contrato de mídia](references/montagem.md). Sem elas, o carrossel mantém espaços ilustrativos identificados, inclusive no ZIP. A versão atual ignora frases fictícias e relatos antigos sem imagens. A prévia desativa os links de compra.

A fonte Manrope acompanha sua [licença OFL](assets/base/OFL.txt).
