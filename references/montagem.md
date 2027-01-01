# Montagem reproduzível

Use Python 3.10 ou superior, só biblioteca padrão. Os caminhos do script e modelo são relativos à pasta instalada da skill. Não edite a instalação ao criar uma oferta. Para cada projeto crie uma pasta privada com oferta.json, midia/, pesquisa.md, checkout.md, arte.md e decisões editoriais. Copie o modelo assets/oferta.json, preencha os campos e gere em destino novo.

```sh
python scripts/render.py trabalho/produto/oferta.json revisao/produto --preview
python scripts/render.py trabalho/produto/oferta.json entrega/produto
python scripts/render.py trabalho entrega-lote
```

Em lote, o primeiro argumento contém uma pasta por oferta, cada uma com oferta.json. O destino é uma pasta por projeto e um ZIP ao lado de cada uma na versão final. Use pastas novas por rodada. Não misture revisão com entrega. Abra index.html localmente ou use servidor limitado à pasta de saída. Se personalizar os arquivos após a geração, regenere o ZIP só com o conteúdo da pasta pública. Não publique automaticamente.

## Contrato do JSON

- produto é o título do documento. tema aceita cinco cores hexadecimais de seis dígitos. Use tinta e apoio escuros, papel e suave claros e destaque de alto contraste. Ajuste tipografia, ritmo, cores e formas à marca no projeto gerado. Preserve as cores funcionais e a ordem.
- hero tem publico, inicio e destaque da headline, sub, legenda do conjunto, cta, condicao de entrega ou cobrança e ver para a âncora interna. Não inserir HTML. Use os nomes reais de arquivo em principal, basico, amostras e bonus. Nomes simples ASCII com extensão webp, png, jpg ou avif, dentro de midia. Se os dois planos incluem o mesmo principal, basico pode repetir principal.
- amostras tem ao menos três linhas com arquivo e alt. Descreva o que a pessoa pode conferir. extra é null por padrão ou um objeto com titulo e itens no formato da FAQ. Só inclua quando for útil. Para uma interação específica do nicho, adapte o bloco no projeto.
- identificacao introduz quatro beneficios com titulo, cena e icone. Ícones internos disponíveis em alvo, tempo, check, livro, coracao, casa, lista, grafico e fala. Também pode usar um nome de arquivo local.
- relatos é uma lista de capturas de depoimentos. Exemplo de formato após conferir a autorização, com a imagem tratada em midia/
  `[{"arquivo":"relato-01.webp","alt":"Descrição fiel e acessível do depoimento autorizado","autorizado":true}]`.
  Registre a autorização fora da pasta pública. Remova dados pessoais desnecessários e metadados. Use nomes neutros. Não envie prints privados à ferramenta de imagem. Não reutilize uma capa ou amostra como prova. Marque true apenas se a imagem foi realmente autorizada. O script filtra a marcação, mas não verifica autenticidade. Registros antigos sem arquivo não viram depoimentos. Migre-os para imagens reais autorizadas. O campo antigo demonstracoes é ignorado.
Exiba somente capturas reais autorizadas entre bônus e planos, sem cortes e com 12 px entre as imagens. Sem capturas, omita a seção e registre a pendência em privado. Nunca simule relatos.
- resumo explica o que acompanha os bônus. bonus contém exatamente cinco objetos com arquivo, nome, uso, centavos inteiros, referencia, fonte privada e gratis booleano. Use avulso e fonte com evidência para preço riscado, estimativa e justificativa para valor estimado, nenhuma e zero se não houver base. Marque gratis apenas quando não houver cobrança separada.
- planos na ordem Completo e Básico. escopo curto e inequívoco. pix e cartao são totais em centavos. parcelas é inteiro. Use zero em parcelas e cartao se indisponível. simulacao true apenas para simulações. Valide se o gateway usa a mesma distribuição do resto de centavos nas primeiras parcelas. Ajuste se necessário. url é HTTPS externo distinto por plano ou vazia em ambos para vendas fechadas. Nunca herde checkout de outro produto.
- comparacao contém item, completo e basico. Os últimos dois são booleanos. Descreva o mínimo comum e a extensão do plano maior. Os cinco bônus são acrescentados automaticamente na mesma ordem. ganho completa a frase “Por mais [diferença] no Pix, …”. garantia recebe texto confirmado ou null. faq contém pares pergunta e resposta. Complete as dúvidas relevantes sem inventar termos.
- Faça inspeção humana antes de entregar. O script valida formato, não veracidade, direitos ou adequação da oferta. Não inclua comentários editoriais no site final.


**Entrega limpa.** Na prévia local, no site, no ZIP e nos materiais entregáveis, nunca exiba avisos de prévia, venda desativada, mensagens de configuração, espaços de exemplo ou instruções internas. Mantenha CTAs sem ação quando a compra estiver desativada. Registre pendências apenas fora da entrega pública. Confira o texto renderizado e os cliques antes de entregar. Nos bônus gratuitos, use preço avulso confirmado em vermelho riscado ao lado de GRÁTIS em verde. Sem preço confirmado, use apenas GRÁTIS.
