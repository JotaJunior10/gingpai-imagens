# GINGPAI Brasil – imagens de produtos

Imagens finais dos produtos da loja GINGPAI Brasil, uma pasta por página de produto. A descrição da Nuvemshop carrega as imagens daqui pelo jsDelivr:

`https://cdn.jsdelivr.net/gh/JotaJunior10/gingpai-imagens@main/<pasta>/<arquivo>`

Para subir a galeria pelo link direto: `https://raw.githubusercontent.com/JotaJunior10/gingpai-imagens/main/<pasta>/<arquivo>`

## Estrutura
- `<produto>/galeria/` — galeria do produto (1024×1024, WebP), na ordem de subida.
- `<produto>/galeria/cores/` — uma foto por cor, para ligar a cada variação.
- `<produto>/descricao/` — fotos e loop da descrição (landing leve).
- `<produto>/alts.md` — texto alternativo de cada imagem.
- `_kit/fontes/` — League Gothic e Zalando Sans Expanded (fontes da identidade, licença SIL OFL).
- `_kit/scripts/` — montagem da descrição, das imagens e das cenas no Gemini (chave só em `GEMINI_API_KEY` ou `.env`, nunca no repositório).

## Regras
- Versão nova de imagem = nome novo (`-v2`): a Nuvemshop e o jsDelivr guardam cópia do nome antigo.
- Nada de fotos originais de terceiros, dossiês ou chaves neste repositório.

## Produtos
| Pasta | Página |
|---|---|
| `luva-boxe-muay-thai/` | Luva de Boxe e Muay Thai GINGPAI 6 a 16 oz (6 cores escuras) |
| `luva-boxe-feminina/` | Luva de Boxe Feminina GINGPAI 6 a 16 oz (rosa, lilás e verde) |
