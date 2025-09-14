# TuPrimeraPagina+Spina

Proyecto Django (patrón MVT) – Biblioteca.

## Requisitos que cumple
- Herencia de plantillas HTML 
- 3 modelos en `models.py`  (`Autor`, `Titulo`, `Genero/Idioma`)
- 1 formulario de alta por cada modelo 
- 1 formulario de búsqueda en BD (por Título) 
- Admin habilitado 

## Cómo correrlo (local)
1. Crear y activar venv (Windows):
2. Instalar dependencias:
3. Migraciones:
4. (Primera vez) crear superusuario:
5. Ejecutar servidor:
- Sitio: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Orden para probar
1. **Ingresar Autor** (Nombre, Apellido, **Fecha de nacimiento**: `dd/mm/aaaa`, `dd-mm-aaaa` o `aaaa-mm-dd`).
2. **Ingresar Género/Idioma** (opcional).
3. **Ingresar Título** (Nombre del libro, Editorial, Saga (opcional), Nº de páginas).
4. **Búsqueda de libro**: por título → muestra Editorial, Saga, Páginas.
5. **Admin**: verificar que todo se guardó.

## Rutas
- `/` – Inicio  
- `/autor/nuevo/` – Ingresar Autor  
- `/genero-idioma/nuevo/` – Ingresar Género/Idioma  
- `/titulo/nuevo/` – Ingresar Título  
- `/buscar/` – Búsqueda de libro  
- `/admin/` – Admin

## Estructura
- `proyecto/` – configuración Django
- `libreria/` – app (models, views, forms, urls)
- `libreria/templates/` – herencia de plantillas (`base/`, `autor/`, `titulo/`, `buscar/`, `genero_idioma/`)
