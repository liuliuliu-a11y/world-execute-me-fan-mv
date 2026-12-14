from fontTools.ttLib import TTFont
from pathlib import Path
from shutil import copyfile
out=Path('fonts')
out.mkdir(exist_ok=True)
for alias,name,weight,style in [('Display','dm-serif-display',400,'normal'),('Slant','dm-serif-display',400,'italic'),('Code','ibm-plex-mono',500,'normal'),('Grotesk','space-grotesk',600,'normal'),('Press','barlow-condensed',800,'normal'),('SongCN','noto-serif-sc',600,'normal'),('HeiCN','noto-sans-sc',500,'normal')]:
    root=Path('node_modules/@fontsource') / name
    subset='chinese-simplified' if name.endswith('-sc') else 'latin'
    src=root/'files'/f'{name}-{subset}-{weight}-{style}.woff'
    font=TTFont(src)
    print(alias,len(font.getBestCmap()),' '.join(k for k in '你的愿望。，？' if ord(k) in font.getBestCmap()))
    font.flavor=None
    font.save(out / f'{alias}.ttf')
    copyfile(root/'LICENSE',out/f'{name}-LICENSE.txt')
