"""Compila e executa as três etapas. A falha de Red é o resultado esperado."""
import os
import pathlib
import subprocess

root = pathlib.Path(__file__).resolve().parent.parent
build = root / 'build'
build.mkdir(exist_ok=True)
compiler = os.environ.get('CC', 'gcc')
for stage in ['red', 'green', 'refactor']:
    executable = build / (stage + ('.exe' if os.name == 'nt' else ''))
    subprocess.run([compiler, '-std=c11', '-Wall', '-Wextra', '-Wpedantic',
                    str(root / (stage + '.c')), '-o', str(executable)], check=True)
    result = subprocess.run([str(executable)], capture_output=True, text=True)
    if stage == 'red':
        assert result.returncode != 0, 'A etapa Red deve falhar antes da implementação.'
        print('RED: falha esperada confirmada.')
    else:
        assert result.returncode == 0, result.stderr
        print(result.stdout.strip())
        print(stage.upper() + ': passou.')
