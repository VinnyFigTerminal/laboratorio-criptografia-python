from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAB = ROOT / 'laboratorio'
SAMPLE = b'Arquivo ficticio para estudo. Nenhum dado pessoal.\n'


def workspace():
    if LAB.is_symlink() or (hasattr(LAB, 'is_junction') and LAB.is_junction()):
        raise ValueError('A pasta nao pode ser um link.')
    LAB.mkdir(exist_ok=True)
    if LAB.resolve().parent != ROOT:
        raise ValueError('Pasta externa ao laboratorio.')
    return LAB


def read_local(name):
    path = workspace() / name
    if path.is_symlink() or path.resolve().parent != LAB.resolve():
        raise ValueError('Link externo nao permitido.')
    if path.stat().st_size > 4096:
        raise ValueError('Arquivo maior que o limite do exemplo.')
    return path.read_bytes()


def write_new(name, data):
    # Criacao exclusiva: nunca sobrescreve um arquivo existente.
    with (workspace() / name).open('xb') as output:
        output.write(data)
