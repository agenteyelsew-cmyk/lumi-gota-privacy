from pathlib import Path
import html,re
root=Path(__file__).resolve().parents[1]
style='body{margin:0;background:#f4f8fb;color:#172d3c;font:17px/1.7 system-ui,sans-serif}main{max-width:850px;margin:32px auto;padding:32px;background:white;border-radius:16px}h1{line-height:1.2;color:#075d66}h2{margin-top:30px;font-size:1.2em}a{color:#075d66;overflow-wrap:anywhere}nav{padding:14px;background:#edf5f9;border-radius:12px}a:focus-visible{outline:3px solid #075d66;outline-offset:4px}@media(max-width:600px){main{margin:0;border-radius:0;padding:22px}}'
def inline(s):
 s=html.escape(s);s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',s);s=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',s);s=re.sub(r'`([^`]+)`',r'<code>\1</code>',s);return s
for source,target,title in [('politica-de-privacidade.md','index.html','Política de Privacidade — Lumi Gota'),('exclusao-de-conta.md','exclusao-de-conta.html','Excluir conta — Lumi Gota')]:
 blocks=[]
 for p in (root/source).read_text().strip().split('\n\n'):
  if p.startswith('# '):blocks.append('<h1>'+inline(p[2:])+'</h1>')
  elif p.startswith('## '):blocks.append('<h2>'+inline(p[3:])+'</h2>')
  else:blocks.append('<p>'+inline(p)+'</p>')
 body='<nav aria-label="Privacidade"><a href="index.html">Política de privacidade</a> · <a href="exclusao-de-conta.html">Solicitar exclusão da conta</a></nav>'+''.join(blocks)
 (root/target).write_text('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+'</title><style>'+style+'</style></head><body><main>'+body+'</main></body></html>\n')
print('Política e página de exclusão geradas a partir dos textos Markdown.')
