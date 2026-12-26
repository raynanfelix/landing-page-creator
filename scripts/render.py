"""Gera uma ou várias ofertas com mídia local. Requer Python 3.10+."""
import argparse
import json
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import urlsplit
from zipfile import ZipFile, ZIP_DEFLATED

BASE = Path(__file__).resolve().parents[1] / 'assets/base'
ICONS = {
    'alvo': 'M12 2a10 10 0 1 0 10 10M12 7a5 5 0 1 0 5 5M12 12l9-9m-5 0h5v5',
    'tempo': 'M12 2a10 10 0 1 0 .01 0M12 6v6l4 3',
    'check': 'M3 12l6 6L21 5',
    'livro': 'M12 6Q7 3 2 5v15q5-2 10 1 5-3 10-1V5q-5-2-10 1v15',
    'coracao': 'M12 21C-9 7 6-2 12 7c6-9 21 0 0 14Z',
    'casa': 'M2 12L12 3l10 9M5 10v11h14V10M10 21v-7h4v7',
    'lista': 'M3 5h2m4 0h12M3 12h2m4 0h12M3 19h2m4 0h12',
    'grafico': 'M3 3v18h18M7 16l5-6 3 3 6-8',
    'fala': 'M3 3h18v14H9l-6 5ZM8 8h8m-8 4h5',
    'x': 'M5 5l14 14M5 19L19 5',
}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def e(value):
    check(isinstance(value, str) and value.strip(), 'Campo de texto vazio')
    return escape(value.strip())


def money(n):
    check(type(n) is int and n > 0, 'Valor em centavos inválido')
    return f'R$ {n // 100},{n % 100:02d}'


def icon(key):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24"><path d="{ICONS[key]}"/></svg>'


def cta(text, target='planos'):
    return f'<a class="cta" href="#{target}">{e(text)} →</a>'


def section(title, body, tag='', attrs=''):
    intro = f'<small>{e(tag)}</small>' if tag else ''
    return f'<section {attrs}><div class="wrap">{intro}<h2>{e(title)}</h2>{body}</div></section>'


def accordion(rows):
    return ''.join(f'<details><summary>{e(r["pergunta"])}</summary><p>{e(r["resposta"])}</p></details>' for r in rows)


def rail(rows, label, kind):
    slides = ''.join(f'<div class="slide">{row}</div>' for row in rows)
    return f'<div class="track {kind}" tabindex="0" role="region" aria-label="{label}">{slides}</div>'


def build(src, out, preview):
    d = json.loads(src.read_text(encoding='utf-8-sig'))
    check(not out.exists() or (out.is_dir() and not any(out.iterdir())), f'Use saída vazia: {out}')
    media = (src.parent / 'midia').resolve()
    files = {}
    def image(name, alt, eager=False):
        check(re.fullmatch(r'[a-zA-Z0-9_-]+[.](webp|png|jpg|avif)', name), 'Nome de mídia inválido')
        path = (media / name).resolve()
        check(path.parent == media and path.is_file() and path.stat().st_size, f'Mídia ausente: {name}')
        files[name] = path
        load = 'eager' if eager else 'lazy'
        return f'<img src="{name}" alt="{e(alt)}" loading="{load}" draggable="false">'

    h, bonus, plans = d['hero'], d['bonus'], d['planos']
    check(len(bonus) == len({b['nome'] for b in bonus}) == 5, 'Use cinco bônus diferentes')
    check(len({d['principal'], *(b['arquivo'] for b in bonus)}) == 6, 'Use seis capas distintas')
    check(len(d['beneficios']) == len({b['icone'] for b in d['beneficios']}) == 4, 'Quatro benefícios e ícones distintos')
    check(len(d['amostras']) >= 3 and all(a['arquivo'] not in (d['principal'], d['basico']) for a in d['amostras']), 'Use três ou mais vistas internas')
    check([p['nome'] for p in plans] == ['Completo','Básico'], 'Ordem dos planos')
    check(plans[0]['pix'] > plans[1]['pix'] > 0, 'Revise os preços')
    check(d['comparacao'] and d['faq'], 'Faltam comparação ou dúvidas')
    palette = ''
    for k in ['tinta','apoio','papel','suave','destaque']:
        color = d['tema'][k]
        check(re.fullmatch('#[a-fA-F0-9]{6}', color), 'Cor inválida')
        palette += f'--{k}:{color};'
    covers = ''.join(image(b['arquivo'], b['nome'], True) for b in bonus)
    kit = '<div class="kit">' + image(d['principal'], d['produto'], True) + '<div class="fan">' + covers + '</div></div>'
    html = f"""<!doctype html><html lang="pt-BR"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(d['produto'])}</title><style>:root{{{palette}}}</style>
<link rel="stylesheet" href="style.css"><body><main>
<section class="hero dark"><div class="wrap">
<div><small>{e(h['publico'])}</small><h1>{e(h['inicio'])} <em>{e(h['destaque'])}</em></h1><p>{e(h['sub'])}</p></div>
<figure>{kit}<figcaption>{e(h['legenda'])}</figcaption></figure>
<div class="actions">{cta(h['cta'])}<p>{e(h['condicao'])}</p><a href="#dentro">{e(h['ver'])} ↓</a></div>
</div></section>"""
    samples = [image(a['arquivo'], a['alt']) for a in d['amostras']]
    html += section('Veja por dentro', rail(samples, 'Amostras', 'pages')+cta(h['cta']), attrs='id="dentro"')
    extra = d.get('extra')
    if extra:
        html += section(extra['titulo'], accordion(extra['itens']), attrs='class="dark"')
    cards = ''
    for b in d['beneficios']:
        art = icon(b['icone']) if b['icone'] in ICONS else image(b['icone'], b['titulo'])
        cards += f'<article>{art}<h3>{e(b["titulo"])}</h3><p>{e(b["cena"])}</p></article>'
    html += section(d['identificacao'], '<div class="benefits">'+cards+'</div>', attrs='class="soft"')
    reviews = [f'<blockquote>“{e(r["texto"])}”<cite>{e(r["autor"])}</cite></blockquote>'
               for r in d['relatos'] if r.get('autorizado') is True]
    title = 'O que dizem os clientes'
    if not reviews:
        if preview:
            title = 'Depoimentos • Prévia fictícia'
            reviews = [f'<blockquote><small>Exemplo fictício • Não publicar</small><p>{e(t)}</p></blockquote>'
                       for t in d['demonstracoes']]
            if not reviews:
                reviews = [f'<blockquote>Espaço para relato autorizado {i}</blockquote>' for i in range(1,4)]
        else:
            title = 'Confira o material em uso'
            reviews = [f'<figure>{image(a["arquivo"],a["alt"])}<figcaption>{e(a["alt"])}</figcaption></figure>' for a in d['amostras']]
    html += section(title, rail(reviews, title, 'reviews'), attrs='class="dark proof"')
    tiles = ''
    for i,b in enumerate(bonus,1):
        ref = b['referencia']
        check(ref in ['avulso','estimativa','nenhuma'], 'Referência inválida')
        value = ''
        if ref != 'nenhuma':
            check(b['fonte'].strip(), 'Documente a referência de valor')
            price = money(b['centavos'])
            value = f'<del>{price}</del>' if ref == 'avulso' else f'<span>Valor estimado {price}</span>'
        label = 'GRÁTIS no Completo' if b['gratis'] is True else 'Incluído no Completo'
        tiles += f"""<article><small>Bônus {i:02d}</small>{image(b['arquivo'],b['nome'])}
<h3>{e(b['nome'])}</h3><p>{e(b['uso'])}</p>{value}<b>{label}</b></article>"""
    html += section('Tudo que você vai receber', f'<p>{e(d["resumo"])}</p><div class="extras">{tiles}</div>'+cta('Quero o Completo com os 5 bônus','completo'), 'Plano Completo')
    diff = money(plans[0]['pix']-plans[1]['pix'])
    body = f'<p>Por mais {diff} no Pix, {e(d["ganho"])}</p><div class="plans">'
    urls = set()
    for i,p in enumerate(plans):
        key = ('completo','basico')[i]
        pack = kit if not i else '<div class="solo">'+image(d['basico'],p['escopo'])+'</div>'
        pay = ''
        n = p['parcelas']
        if n:
            check(type(n) is int and 0 < n <= p['cartao'], 'Parcelas inválidas')
            v,r = divmod(p['cartao'],n)
            pay = f'{r}× de {money(v+1)} + ' if r else ''
            pay += f'{n-r}× de {money(v)} no cartão'
            if p['cartao'] != p['pix']:
                pay += ' • Total '+money(p['cartao'])
            pay = ('Simulação • ' if p['simulacao'] else 'ou ')+pay
        rows = [(r['item'],r[key]) for r in d['comparacao']]+[(b['nome'],not i) for b in bonus]
        listing = ''
        for name,ok in rows:
            check(type(ok) is bool, 'Use true ou false na comparação')
            mark = icon('check' if ok else 'x')
            label = 'Incluído' if ok else 'Não incluído'
            listing += f'<li class="{key if ok else "no"}">{mark}<span><span class="sr">{label} </span>{e(name)}</span></li>'
        url = p['url']
        action = '<p>Vendas ainda não abertas</p>'
        if url:
            u = urlsplit(url)
            check(u.scheme == 'https' and u.hostname and not u.username and url not in urls, 'Confira os links HTTPS distintos')
            urls.add(url)
            check(preview or not p['simulacao'], 'Confirme o cartão antes de ativar o checkout')
            if not preview:
                action = f'<a class="cta" href="{e(url)}">{e(p["cta"])} →</a>'
        if preview:
            action = f'<button disabled>{e(p["cta"])}</button><p>Prévia • Compra desativada</p>'
        body += f"""<article id="{key}" class="plan {'dark' if not i else ''}"><small>{e(p['escopo'])}</small>
<h3>{e(p['nome'])}</h3>{pack}<div class="price">{money(p['pix'])} no Pix</div>
<div class="pay">{pay}</div><ul>{listing}</ul>{action}</article>"""
    check(len(urls) in (0,2) or preview, 'Forneça ambos os destinos ou nenhum')
    body += '</div>'
    if d.get('garantia'):
        body += '<aside>'+e(d['garantia'])+'</aside>'
    html += section('Escolha seu plano', body, attrs='id="planos" class="soft"')
    html += section('Dúvidas frequentes', accordion(d['faq'])+cta('Escolher meu plano'))
    html += '</main><script src="site.js"></script></body></html>'
    out.mkdir(parents=True,exist_ok=True)
    for name,path in files.items():
        shutil.copyfile(path,out/name)
    for name in ['manrope.woff2','OFL.txt','site.js','style.css']:
        shutil.copyfile(BASE/name,out/name)
    (out/'index.html').write_text(html,encoding='utf8')
    if not preview:
        with ZipFile(out.with_name(out.name+'.zip'),'x',ZIP_DEFLATED) as z:
            for file in sorted(out.iterdir()):
                z.write(file,file.name)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('source',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--preview',action='store_true')
    args = parser.parse_args()
    if args.source.is_file():
        build(args.source,args.out,args.preview)
    else:
        sources = sorted(args.source.glob('*/oferta.json'))
        check(sources,'Nenhuma oferta no lote')
        for src in sources:
            build(src,args.out/src.parent.name,args.preview)

