"""Demonstração: armazenar senha com bcrypt (baseado em Blowfish) em MySQL.

A senha nunca é gravada em texto puro, só o hash.
Atenção: a tabela 'usuarios' é apagada e recriada a cada execução.
Conexão: variáveis DB_HOST, DB_NAME, DB_USER e DB_PASSWORD.
"""
import getpass
import os
import time

import bcrypt
import mysql.connector


def main():
    con = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "md5"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
    )
    cursor = con.cursor()

    print("=== Computação quântica: teste de criptografia ===\n")
    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    login = input("Digite seu login: ")
    senha = getpass.getpass("Digite sua senha: ")

    cursor.execute("DROP TABLE IF EXISTS usuarios")
    cursor.execute(
        """CREATE TABLE usuarios (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(50) NOT NULL,
            idade INT,
            login VARCHAR(50) NOT NULL,
            senha_hash VARCHAR(255) NOT NULL
        )"""
    )

    senha_hash = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt())
    cursor.execute(
        "INSERT INTO usuarios (nome, idade, login, senha_hash) VALUES (%s, %s, %s, %s)",
        (nome, idade, login, senha_hash.decode("utf-8")),
    )
    con.commit()
    print("\nHash gravado:", senha_hash.decode("utf-8"))

    tentativa = getpass.getpass("\nDigite sua senha novamente: ")
    cursor.execute("SELECT senha_hash FROM usuarios WHERE login = %s", (login,))
    (hash_salvo,) = cursor.fetchone()

    inicio = time.perf_counter()
    correta = bcrypt.checkpw(tentativa.encode("utf-8"), hash_salvo.encode("utf-8"))
    tempo = time.perf_counter() - inicio

    print("Senha correta." if correta else "Senha incorreta.")
    print(f"Tempo da verificação: {tempo:.4f} segundos")

    cursor.close()
    con.close()


if __name__ == "__main__":
    main()
