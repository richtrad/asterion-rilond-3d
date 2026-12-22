"""Parametrické sestavení vlastního Rilondu bez knižních předloh."""
from pathlib import Path
import os,subprocess,sys
R=Path(__file__).resolve().parent
os.chdir(R)
for name in ['tmp','Kontrola','Prameny']:(R/name).mkdir(exist_ok=True)
os.environ['TEMP']=os.environ['TMP']=str(R/'tmp')
os.environ['PYTHONUTF8']='1'
os.environ['PYTHONDONTWRITEBYTECODE']='1'
def run(n,*args):subprocess.run([sys.executable,'Zdroj/'+n+'.py',*args],check=True)
run('mesto')
run('priprava')
run('plan_modelu','.','tmp/Plan.png')
run('web')
run('shoda')
print('Otevřete Rilond.html v prohlížeči s WebGL 2.')

