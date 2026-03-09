'''
1.  Base de Datos
CONECTAR a PostgreSQL (host, puerto, db, usuario, contraseña)
ABRIR cursor

CREAR TABLA autores       (id, nombre)
CREAR TABLA categorias    (id, nombre)
CREAR TABLA libros        (id, titulo, precio, rating, categoria_id → FK, en_stock, url)
CREAR TABLA libros_autores (libro_id → FK, autor_id → FK)   ← tabla pivot muchos-a-muchos

HACER COMMIT
CERRAR cursor y conexión
'''
'''
2. Scraping (BeautifulSoup)
CREAR sesión HTTP (requests.Session)
DEFINIR lista de autores ficticios
DEFINIR diccionario de conversión: {"One":1, "Two":2, ..., "Five":5}

FUNCIÓN scrapeaPagina(numero_pagina):
    GET https://books.toscrape.com/catalogue/page-{numero_pagina}.html
    PARSEAR HTML con BeautifulSoup

    PARA CADA article.product_pod EN la página:
        EXTRAER titulo, rating (convertido a número), precio, stock, url_libro

        GET url_libro  ← página individual del libro
        EXTRAER categoria desde el breadcrumb (li[2])

        ASIGNAR autor aleatorio de la lista

        AGREGAR {titulo, precio, rating, categoria, stock, url, autor} a lista

    RETORNAR lista

EJECUTAR scrapeaPagina en paralelo para páginas 1..50 (5 hilos)
GUARDAR todos los libros en libros.json
'''
'''
3. Insertar Datos
LEER libros.json
CONECTAR a PostgreSQL
ABRIR cursor

PARA CADA libro EN la lista:

    1. BUSCAR autor en tabla autores
       SI no existe → INSERTAR y guardar autor_id
       SI existe    → guardar autor_id

    2. BUSCAR categoria en tabla categorias
       SI no existe → INSERTAR y guardar categoria_id
       SI existe    → guardar categoria_id

    3. INSERTAR libro (titulo, precio limpio, rating, categoria_id, stock, url)
       GUARDAR libro_id

    4. INSERTAR en libros_autores (libro_id, autor_id)

HACER COMMIT
CERRAR cursor y conexión
'''
'''
4. Imdexacion y Requests
CREAR ÍNDICE en libros(categoria_id)          ← acelera búsquedas por categoría
CREAR ÍNDICE en autores(nombre)               ← acelera búsquedas por nombre
CREAR ÍNDICE en libros_autores(autor_id)      ← acelera JOINs

CONSULTAS DE EJEMPLO:
  - Libros más baratos (precio < 15, ORDER BY precio)
  - Libros con rating = 5
  - Libros de una categoría (JOIN con categorias)
  - Todos los libros de un autor (JOIN triple: libros → libros_autores → autores)
'''
'''
5. Main
main():
    crear_tablas()
    libros = scrapear_paginas(1..50)   ← BeautifulSoup + threads
    guardar_json(libros)
    insertar_en_postgres(libros)       ← cursor + psycopg2
    crear_indices()
    hacer_consultas()
    
    
    
    
    
    
    for article.product_pod in soup.find_all('article', class_product_pod'):

titulo article.h3.a['title']
precio article.find('p', class_='price_color').text[1:]
rating clase article.p['class'][1]
rating numero rating.get(rating_clase, )
url_Libro url_base+ article.h3.a["href"]
autor autores[numero_pagina % Len(autores)]
categoria soup.find('ul', class="breadcrumb").find_all("Li')[2].a.text.strip()
conexion_db psycopg2.connect(
host Localhost'
port '5432',
)

database 'Libros',
user postgres',
password Admin1234'
cursor = conexion_db.cursor()
cursor.execute("INSERT INTO autores (nombre) VALUES (%s) ON CONFLICT (nombre) DO NOTHING RETURNING id", (autor,))
autor_id = cursor.fetchone() [8] if cursor.rowcount > B else cursor.execute("SELECT id FROM autores WHERE nombre = %s", (autor,)).fetchone()[0]
cursor.execute("INSERT INTO categorias (nombre) VALUES (%s) ON CONFLICT (nombre) DO NOTHING RETURNING id", (categoria,))
categoria_id = cursor.fetchone() [8] if cursor.rowcount > 0 else cursor.execute("SELECT id FROM categorias WHERE nombre= %s", (categoria,)).fetchone()[0]
cursor.execute("""
INSERT INTO Libros (titulo, precio, rating, categoria_id, url)

'''