"""Cifra apenas o exemplo fixo, preservando o original."""
from cryptography.fernet import Fernet
from lab import SAMPLE, workspace, read_local, write_new


def main():
    folder = workspace()
    names = ('exemplo.txt', 'chave.key', 'exemplo.fernet', 'recuperado.txt')
    if any((folder / n).exists() or (folder / n).is_symlink() for n in names):
        raise FileExistsError('Artefatos existentes. Use uma nova copia limpa do projeto.')
    key = Fernet.generate_key()
    write_new('exemplo.txt', SAMPLE)
    write_new('chave.key', key)
    original = read_local('exemplo.txt')
    if original != SAMPLE:
        raise ValueError('Apenas o exemplo ficticio fixo pode ser processado.')
    write_new('exemplo.fernet', Fernet(key).encrypt(original))
    print('Copia cifrada criada. Original preservado em laboratorio/exemplo.txt.')
    print('Chave de teste em laboratorio/chave.key. Nao publique essa pasta.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f'Operacao interrompida: {error}')
