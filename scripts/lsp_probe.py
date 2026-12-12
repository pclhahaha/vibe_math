import json
import os
import sys
import time
import urllib.parse

sys.path.insert(0, 'scripts')
import lean_lsp as L

text = 'example : 1 + 1 = 2 := by\n  exact 3\n'
path = os.path.join(L.PROJ, 'ProbeLsp.lean')
open(path, 'w', encoding='utf-8').write(text)
uri = 'file:///' + path.replace('\\', '/')

lsp = L.Lsp()
print('server pid', lsp.proc.pid, flush=True)
r = lsp.request('initialize', {
    'processId': os.getpid(),
    'rootUri': 'file:///' + L.PROJ.replace('\\', '/'),
    'capabilities': {},
})
print('init', 'result' in r, flush=True)
lsp.notify('initialized', {})
lsp.notify('textDocument/didOpen', {'textDocument': {
    'uri': uri, 'languageId': 'lean4', 'version': 1, 'text': text},
    'dependencyBuildMode': 'never'})
time.sleep(20)
msgs = []
while not lsp.q.empty():
    msgs.append(lsp.q.get())
print('messages', len(msgs), flush=True)
for m in msgs[:10]:
    print(' ', m.get('method'), str(m.get('params', {}))[:100], flush=True)
print('stderr:', ''.join(lsp.stderr[-20:])[:800], flush=True)
lsp.close()
