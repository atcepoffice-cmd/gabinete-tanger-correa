# Site de António Tânger Corrêa – como publicar e manter

## O que está nesta pasta
- `index.html` – o site.
- `politica-de-privacidade.html`, `favicon.svg`, `robots.txt`, `fonts/` – restante site (as letras estão aqui dentro, sem Google Fonts).
- `config.js` – definições (estatísticas de visitas).
- `data/` – os dados que o site mostra: `atividade.json` (números parlamentares), `videos.json`, `artigos.json`.
- `scripts/` e `.github/workflows/site.yml` – a tarefa automática.
- `fotos/` (opcional, crie-a) – fotografias próprias: `foto-1.jpg` … `foto-12.jpg`. Entram sozinhas no carrossel e na galeria.

## Publicar (GitHub Pages, grátis)
1. Crie conta em github.com.
2. "New repository" → nome `tanger-correa-site` → Public → Create.
3. "Add file" → "Upload files" → arraste **todo o conteúdo** desta pasta (incluindo `.github`; se a pasta oculta não subir, veja a nota abaixo) → "Commit changes".
4. Settings → Pages → em "Source" escolha **GitHub Actions**.
5. Separador "Actions" → "Atualizar e publicar o site" → "Run workflow". Ao fim de 1–2 minutos o endereço aparece em Settings → Pages.
6. Endereço próprio: compre o domínio, em Settings → Pages → "Custom domain" escreva-o, aponte o DNS como o GitHub indicar e marque "Enforce HTTPS".

Nota: o GitHub pelo navegador por vezes não carrega pastas que começam por ponto. Se `.github` não subir, vá a "Add file" → "Create new file", escreva `.github/workflows/site.yml` como nome e cole o conteúdo do ficheiro.

## O que se atualiza sozinho (de 30 em 30 minutos)
- **Vídeos**: os mais recentes do canal youtube.com/@antoniotangercorrea.
- **Atividade parlamentar** (uma vez por dia): lê as bases de dados abertas do ParlTrack. Os números nunca descem e, se a fonte falhar, o site mantém os anteriores. O site mostra a data dos dados. Atenção: a base das emendas do ParlTrack esteve parada desde fevereiro de 2026, por isso essa linha pode atrasar-se.
- **Artigos do SOL**: manual. Edite `data/artigos.json` no GitHub (lápis ✏️) e acrescente, no topo, um bloco com título, endereço, data (`AAAA-MM-DD`) e jornal.

## Alterar textos e fotos
Edite `index.html` no GitHub (lápis ✏️) e grave. O site atualiza em 1–2 minutos.

## Português e inglês
O botão **EN / PT**, no cabeçalho, muda o site todo de idioma e a escolha fica guardada no navegador do visitante. Para enviar a versão em inglês a alguém, use `https://SEU-ENDEREÇO/?lang=en`. Os títulos de vídeos e artigos mantêm-se no idioma original; se quiser a tradução de um título, acrescente `"titulo_en": "..."` ao bloco respetivo em `data/videos.json` ou `data/artigos.json`.

## Estatísticas de visitas (sem cookies)
Está desligado por defeito. Para ligar, abra `config.js` no GitHub (lápis) e preencha:
- **Cloudflare Web Analytics** (grátis): `provider: 'cloudflare'` e `id:` o token que a Cloudflare dá ao criar o site.
- **Umami Cloud** (grátis até um limite): `provider: 'umami'` e `id:` o "Website ID".
- **Plausible** (pago): `provider: 'plausible'` e `id:` o domínio do site.
A página de privacidade passa a dizer sozinha que há estatísticas anónimas.

## Textos que o gabinete deve rever
A secção **Prioridades** (quatro textos curtos) foi escrita com base nas comissões e delegações dele e na frase de apresentação. Confirme que reflete a posição dele. Edite-a em `index.html` (procure `id="prioridades"`; a tradução em inglês está mais abaixo, no bloco `var EN`).

## Atualização 26/10/2026
- Números da atividade parlamentar vindos do AssistEU (data/atividade.json, editar à mão); o atualizador automático do ParlTrack foi desligado no workflow.
- Logo Patriots for Europe: colocar o ficheiro oficial em fotos/patriots-for-europe.png (até lá aparece o nome em texto).

## Novembro 2026
- Newsletters: acrescentar entradas em data/newsletters.json ([{"data":"Outubro 2026","titulo":"...","titulo_en":"...","url":"..."}]); a secção "Arquivo de newsletters" aparece sozinha quando houver itens.
- TikTok: colar o link em SOCIAL.tiktok no index.html (o ícone aparece quando houver link). YouTube: @antoniotangercorrea.
- Newsletters: a página principal mostra as 3 mais recentes (as primeiras de data/newsletters.json); newsletters.html mostra todas (lista embutida no próprio ficheiro: ao acrescentar uma edição, atualizar também o index.html e newsletters.html, ou pedir ao Claude).
