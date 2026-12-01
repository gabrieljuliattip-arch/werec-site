# Site We Rec

Site estático da We Rec (werec.com.br), hospedado no Cloudflare Pages.

- `build.py`: gera as páginas HTML em `site/`. Os textos, as fotos e os contatos ficam nele.
- `site/`: pasta publicada. No Cloudflare Pages, use output directory = `site` e deixe o build command vazio.

## Atualizar
1. Edite `build.py`. Os contatos (WHATSAPP, EMAIL) ficam no topo do arquivo.
2. Rode `python3 build.py`.
3. Faça commit e push. O Cloudflare publica sozinho.

## Pendências
- Preencher WHATSAPP e EMAIL.
- As imagens e os vídeos ainda vêm do CDN da GoDaddy (provisório). Troque pelos arquivos originais antes de cancelar a GoDaddy.
