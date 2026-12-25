import sys
g=open('ghost-editor/page.tmpl',encoding='utf8').read()
head=g[:g.index('<div class="s clip" id="s1">')]; js=g[g.index('</div>\n<script>'):g.index('// 1\n')]; tail=g[g.index('window.__timelines='):]
r=lambda p:open(p,encoding='utf8').read()
open(sys.argv[1]+'/page.tmpl','w',encoding='utf8').write(head+r(sys.argv[2]+'.html')+js+r(sys.argv[2]+'.js')+tail)
