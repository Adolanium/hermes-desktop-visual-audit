"""Build a sparse disposable working tree against an existing local base object."""
from pathlib import Path
import subprocess
t=Path(__file__).resolve().parent; scratch=t/'.remaining-test-profile'; assert scratch.is_dir()
w=scratch/'home';w.mkdir();src=Path.home()/'.hermes/hermes-agent'
def git(cwd,*args):return subprocess.check_output(['git','-C',str(cwd),*args],text=True).strip()
git(w,'init','-q','-b','audit-visual'); g=w/'.git'; (g/'objects/info/alternates').write_text(git(src,'rev-parse','--path-format=absolute','--git-path','objects')+'\n')
base=git(src,'rev-parse','HEAD');git(w,'update-ref','refs/heads/audit-visual',base);git(w,'update-ref','refs/heads/main',base);git(w,'config','core.sparseCheckout','true');git(w,'config','core.sparseCheckoutCone','false')
files=['.nvmrc','.prettierrc','LICENSE','SOUL.md','activate.fish'];(g/'info/sparse-checkout').write_text(''.join('/'+n+'\n' for n in files));git(w,'read-tree','-mu','HEAD');(g/'info/exclude').write_text('/*\n!/review-samples/\n')
(w/'.nvmrc').write_text('30\n');(w/'SOUL.md').write_text('# Garden journal\n\nRecord the soil temperature.\n\n'+'Weekly observation. '*16+'\n');(w/'activate.fish').unlink()
p=w/'review-samples';p.mkdir();(p/'overview.md').write_text('# Review sample\n\nA local preview for the Hermes audit.\n');(p/'a-long-garden-inventory-record-with-a-shared-prefix-spring.txt').write_text('Spring plot inventory\n');(p/'a-long-garden-inventory-record-with-a-shared-prefix-autumn.txt').write_text('Autumn plot inventory\n')
print(git(w,'status','--short'))
