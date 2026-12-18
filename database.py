import sqlite3
from animais import Cachorro, Gato, Ave

def conectar():
    conexao = sqlite3.connect("vittapet.db")
    conexao.execute("PRAGMA foreign_keys = ON")
    return conexao

def criar_tabelas():
    conexao = conectar()
    cursor = conexao.cursor()
        
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS animais (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER NOT NULL,
            peso REAL NOT NULL,
            tipo TEXT NOT NULL,
            caracteristica TEXT NOT NULL,
            tutor TEXT NOT NULL
            )        
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS veterinarios(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            crmv TEXT NOT NULL UNIQUE,
            especialidade TEXT NOT NULL
            )
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            animal_id INTEGER NOT NULL,
            veterinario_id INTEGER NOT NULL,
            data TEXT NOT NULL,
            horario TEXT NOT NULL,
            descricao TEXT NOT NULL,
             
              
            FOREIGN KEY (animal_id) REFERENCES animais(id),
            FOREIGN KEY (veterinario_id) REFERENCES veterinarios(id),
               
            UNIQUE (veterinario_id, data, horario)
            )
        """)

    conexao.commit()
    conexao.close()

    print("Tabelas criadas com sucesso!")


def salvar_animal(animal):
    conexao = conectar()
    cursor = conexao.cursor()

    tipo = type(animal).__name__

    if isinstance(animal,Cachorro):
        caracteristica = animal.raca

    elif isinstance(animal, Gato):
        caracteristica = animal.cor

    elif isinstance (animal, Ave):
        caracteristica = animal.especie

    cursor.execute("""
    INSERT INTO animais (nome, idade, peso, tipo, caracteristica, tutor)
    VALUES (?, ?, ?, ?, ?, ?)
 """, (
    animal.nome,
    animal.idade,
    animal.peso,
    tipo,
    caracteristica,
    animal.tutor
))
    conexao .commit()
    conexao.close()

    print("Animal salvo no banco de dados!")


def salvar_veterinario(veterianrio):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO veterinarios (nome, crmv, especialidade)
        VALUES (?, ?, ?)
    """, (
        veterianrio.nome,
        veterianrio.crmv,
        veterianrio.especialidade
    ))

    conexao.commit()
    conexao.close()
    print("Veterinário salvo no banco de dados!")

def salvar_consulta(consulta):
    conexao = conectar()
    cursor = conexao.cursor()

    try:
        cursor.execute("""
            SELECT id FROM animais
            WHERE nome = ? AND tutor = ?
            """,(
                consulta.animal.nome,
                consulta.animal.tutor
            ))
        animal = cursor.fetchone()

        if animal is None:
            raise ValueError("Animal não encontrado no banco de dados!")

        cursor.execute("""
            SELECT id FROM veterinarios
            WHERE crmv = ?
        """,(consulta.veterinario.crmv,
            ))

        veterinario = cursor.fetchone()
        if veterinario is None:
            raise ValueError("Veterinário não encontrado no banco de dados!")

        cursor.execute("""
            INSERT INTO consultas (
                animal_id,
                veterinario_id,
                data,
                horario,
                descricao
            )
            VALUES(?, ?, ?, ?, ?)
        """, (
            animal[0],
            veterinario[0],
            consulta.data.isoformat(),
            consulta.horario.isoformat(),
            consulta.descricao
        ))

        conexao.commit()
        print("Consulta salva no banco de dados!")

    except sqlite3.IntegrityError as erro:
        conexao.rollback()
        raise ValueError(
            "Este veterinário já possui consulta nesse horário!"
        ) from erro

    finally:
        conexao.close()

