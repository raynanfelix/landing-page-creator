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
- relatos recebe objetos com texto, autor e autorizado booleano. Só use true com autorização verificável. Guarde os comprovantes em privado. demonstracoes recebe frases fictícias de teste como strings, sem identificação pessoal. Em --preview, sem relatos reais, aparecem marcadas como fictícias e as compras permanecem desativadas. Em saída final, sem autorizações, o espaço de prova usa material em uso com legenda. Prefira casos de aplicação distintos e retire repetições na revisão. Nunca publique depoimentos inventados ou dados de clientes sem autorização.
- resumo explica o que acompanha os bônus. bonus contém exatamente cinco objetos com arquivo, nome, uso, centavos inteiros, referencia, fonte privada e gratis booleano. Use avulso e fonte com evidência para preço riscado, estimativa e justificativa para valor estimado, nenhuma e zero se não houver base. Marque gratis apenas quando não houver cobrança separada.
- planos na ordem Completo e Básico. escopo curto e inequívoco. pix e cartao são totais em centavos. parcelas é inteiro. Use zero em parcelas e cartao se indisponível. simulacao true apenas para simulações. Valide se o gateway usa a mesma distribuição do resto de centavos nas primeiras parcelas. Ajuste se necessário. url é HTTPS externo distinto por plano ou vazia em ambos para vendas fechadas. Nunca herde checkout de outro produto.
- comparacao contém item, completo e basico. Os últimos dois são booleanos. Descreva o mínimo comum e a extensão do plano maior. Os cinco bônus são acrescentados automaticamente na mesma ordem. ganho completa a frase “Por mais [diferença] no Pix, …”. garantia recebe texto confirmado ou null. faq contém pares pergunta e resposta. Complete as dúvidas relevantes sem inventar termos.
- Faça inspeção humana antes de entregar. O script valida formato, não veracidade, direitos ou adequação da oferta. Não inclua comentários editoriais no site final.

