"""Recupera o exemplo em um arquivo separado."""
from cryptography.fernet import Fernet, InvalidToken
from lab import SAMPLE, read_local, write_new


def main():
    data = Fernet(read_local('chave.key')).decrypt(read_local('exemplo.fernet'))
    if data != SAMPLE:
        raise ValueError('Conteudo diferente do exemplo ficticio.')
    write_new('recuperado.txt', data)
    print('Recuperado: laboratorio/recuperado.txt. Conteudo conferido byte a byte.')


if __name__ == '__main__':
    try:
        main()
    except InvalidToken:
        raise SystemExit('Falha de autenticacao: chave incorreta ou arquivo adulterado.')
    except (OSError, ValueError) as error:
        raise SystemExit(f'Operacao interrompida: {error}')
