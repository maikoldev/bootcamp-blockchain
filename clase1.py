# Script en español: pide un usuario, crea/guarda un secreto y muestra una clave de 10 caracteres que cambia cada 30 segundos

import os
import json
import time
import hmac
import hashlib
import base64
import secrets

USERS_FILE = os.path.join(os.path.dirname(__file__), 'users.json')

print()


def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_users(users):
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)

def generate_secret():
    # Genera un secreto en base32 (fácil de almacenar y convertir)
    return base64.b32encode(secrets.token_bytes(10)).decode('utf-8')


def code_for(secret):
    # Deriva una clave alfanumérica a partir del secreto y del intervalo de 30s
    try:
        key = base64.b32decode(secret, casefold=True)
    except Exception:
        key = secret.encode('utf-8')
    interval = int(time.time()) // 30
    msg = interval.to_bytes(8, 'big')
    digest = hmac.new(key, msg, hashlib.sha256).digest()
    # Codifica y filtra a alfanumérico; toma los primeros 10 caracteres
    b32 = base64.b32encode(digest).decode('utf-8').lower()
    alnum = ''.join(ch for ch in b32 if ch.isalnum())
    return (alnum + '0'*10)[:10]


def main():
    users = load_users()
    username = input('Ingrese nombre de usuario nuevo (o existente): ').strip()
    if not username:
        print('Nombre de usuario vacío. Saliendo.')
        return

    if username in users:
        secret = users[username]
        print(f'Usuario existente: {username}. Usando secreto guardado.')
    else:
        secret = generate_secret()
        users[username] = secret
        save_users(users)
        print(f'Usuario creado: {username}. Secreto guardado en users.json')

    print('Secreto (guárdelo si lo necesita):', secret)
    print('Mostrando clave de 10 caracteres que cambia cada 30 segundos. Presione Ctrl+C para salir.')

    try:
        last = None
        while True:
            code = code_for(secret)
            remaining = 30 - (int(time.time()) % 30)
            # Muestra una línea con refresco cada segundo
            print(f"Usuario: {username}  Clave actual: {code}  (cambia en {remaining}s)", end='\r')
            time.sleep(1)
    except KeyboardInterrupt:
        print('\nSaliendo.')


if __name__ == '__main__':
    main()
