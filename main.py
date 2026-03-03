"""
Sistema de Gestión de Biblioteca Digital

Este módulo implementa un sistema completo para gestionar una biblioteca digital,
incluyendo clases para Libro, Usuario y Biblioteca con todas las funcionalidades
requeridas según las especificaciones.
"""

from typing import Dict, List, Set, Tuple, Optional
from datetime import datetime


class Libro:
    """
    Representa un libro en la biblioteca digital.

    Atributos inmutables (título y autor) se almacenan en tuplas para garantizar
    que no puedan ser modificados una vez creado el libro.
    """

    def __init__(self, titulo: str, autor: str, categoria: str, isbn: str):
        """
        Inicializa un nuevo libro.

        Args:
            titulo: Título del libro (inmutable)
            autor: Autor del libro (inmutable)
            categoria: Categoría del libro
            isbn: ISBN único del libro
        """
        self._titulo_autor: Tuple[str, str] = (titulo, autor)  # Tupla para atributos inmutables
        self.categoria = categoria
        self.isbn = isbn
        self._prestado = False
        self._fecha_prestamo: Optional[datetime] = None

    @property
    def titulo(self) -> str:
        """Obtiene el título del libro (propiedad de solo lectura)."""
        return self._titulo_autor[0]

    @property
    def autor(self) -> str:
        """Obtiene el autor del libro (propiedad de solo lectura)."""
        return self._titulo_autor[1]

    @property
    def prestado(self) -> bool:
        """Verifica si el libro está actualmente prestado."""
        return self._prestado

    @property
    def fecha_prestamo(self) -> Optional[datetime]:
        """Obtiene la fecha en que se prestó el libro."""
        return self._fecha_prestamo

    def prestar(self) -> bool:
        """
        Marca el libro como prestado.

        Returns:
            bool: True si se pudo prestar, False si ya estaba prestado
        """
        if not self._prestado:
            self._prestado = True
            self._fecha_prestamo = datetime.now()
            return True
        return False

    def devolver(self) -> bool:
        """
        Marca el libro como devuelto.

        Returns:
            bool: True si se pudo devolver, False si no estaba prestado
        """
        if self._prestado:
            self._prestado = False
            self._fecha_prestamo = None
            return True
        return False

    def __str__(self) -> str:
        """Representación en cadena del libro."""
        estado = "Prestado" if self._prestado else "Disponible"
        return f"'{self.titulo}' por {self.autor} (ISBN: {self.isbn}) - {self.categoria} - {estado}"

    def __repr__(self) -> str:
        """Representación oficial del objeto."""
        return f"Libro(titulo='{self.titulo}', autor='{self.autor}', categoria='{self.categoria}', isbn='{self.isbn}')"


class Usuario:
    """
    Representa un usuario de la biblioteca.

    Cada usuario tiene una lista de libros actualmente prestados y un ID único.
    """

    def __init__(self, nombre: str, usuario_id: str):
        """
        Inicializa un nuevo usuario.

        Args:
            nombre: Nombre completo del usuario
            usuario_id: ID único del usuario
        """
        self.nombre = nombre
        self.usuario_id = usuario_id
        self.libros_prestados: List[Libro] = []  # Lista para gestionar libros prestados

    def prestar_libro(self, libro: Libro) -> bool:
        """
        Añade un libro a la lista de libros prestados del usuario.

        Args:
            libro: Libro a prestar

        Returns:
            bool: True si se pudo prestar el libro
        """
        if libro.prestar():
            self.libros_prestados.append(libro)
            return True
        return False

    def devolver_libro(self, libro: Libro) -> bool:
        """
        Devuelve un libro de la lista de libros prestados del usuario.

        Args:
            libro: Libro a devolver

        Returns:
            bool: True si se pudo devolver el libro
        """
        if libro in self.libros_prestados and libro.devolver():
            self.libros_prestados.remove(libro)
            return True
        return False

    def listar_libros_prestados(self) -> List[Libro]:
        """
        Obtiene la lista de libros actualmente prestados.

        Returns:
            List[Libro]: Lista de libros prestados
        """
        return self.libros_prestados.copy()

    def tiene_libro(self, isbn: str) -> bool:
        """
        Verifica si el usuario tiene un libro específico prestado.

        Args:
            isbn: ISBN del libro a verificar

        Returns:
            bool: True si tiene el libro, False en caso contrario
        """
        return any(libro.isbn == isbn for libro in self.libros_prestados)

    def __str__(self) -> str:
        """Representación en cadena del usuario."""
        return f"Usuario: {self.nombre} (ID: {self.usuario_id}) - {len(self.libros_prestados)} libros prestados"

    def __repr__(self) -> str:
        """Representación oficial del objeto."""
        return f"Usuario(nombre='{self.nombre}', usuario_id='{self.usuario_id}')"


class Biblioteca:
    """
    Gestiona las colecciones de libros, usuarios y préstamos de la biblioteca.

    Utiliza estructuras de datos eficientes:
    - Diccionario para libros (ISBN como clave)
    - Conjunto para IDs de usuarios únicos
    - Diccionario para usuarios (ID como clave)
    """

    def __init__(self, nombre: str = "Biblioteca Digital"):
        """
        Inicializa la biblioteca.

        Args:
            nombre: Nombre de la biblioteca
        """
        self.nombre = nombre
        self.libros: Dict[str, Libro] = {}  # Diccionario para acceso eficiente por ISBN
        self.usuarios: Dict[str, Usuario] = {}  # Diccionario para acceso eficiente por ID
        self.usuario_ids: Set[str] = set()  # Conjunto para garantizar IDs únicos

    def añadir_libro(self, titulo: str, autor: str, categoria: str, isbn: str) -> bool:
        """
        Añade un nuevo libro a la biblioteca.

        Args:
            titulo: Título del libro
            autor: Autor del libro
            categoria: Categoría del libro
            isbn: ISBN del libro

        Returns:
            bool: True si se añadió correctamente, False si el ISBN ya existe
        """
        if isbn in self.libros:
            return False

        nuevo_libro = Libro(titulo, autor, categoria, isbn)
        self.libros[isbn] = nuevo_libro
        return True

    def quitar_libro(self, isbn: str) -> bool:
        """
        Elimina un libro de la biblioteca.

        Args:
            isbn: ISBN del libro a eliminar

        Returns:
            bool: True si se eliminó correctamente, False si no existe o está prestado
        """
        if isbn not in self.libros:
            return False

        libro = self.libros[isbn]
        if libro.prestado:
            return False

        del self.libros[isbn]
        return True

    def registrar_usuario(self, nombre: str, usuario_id: str) -> bool:
        """
        Registra un nuevo usuario en la biblioteca.

        Args:
            nombre: Nombre del usuario
            usuario_id: ID único del usuario

        Returns:
            bool: True si se registró correctamente, False si el ID ya existe
        """
        if usuario_id in self.usuario_ids:
            return False

        nuevo_usuario = Usuario(nombre, usuario_id)
        self.usuarios[usuario_id] = nuevo_usuario
        self.usuario_ids.add(usuario_id)
        return True

    def dar_de_baja_usuario(self, usuario_id: str) -> bool:
        """
        Da de baja a un usuario de la biblioteca.

        Args:
            usuario_id: ID del usuario a dar de baja

        Returns:
            bool: True si se dio de baja correctamente, False si no existe o tiene libros prestados
        """
        if usuario_id not in self.usuarios:
            return False

        usuario = self.usuarios[usuario_id]
        if usuario.libros_prestados:
            return False

        del self.usuarios[usuario_id]
        self.usuario_ids.remove(usuario_id)
        return True

    def prestar_libro(self, isbn: str, usuario_id: str) -> bool:
        """
        Presta un libro a un usuario.

        Args:
            isbn: ISBN del libro a prestar
            usuario_id: ID del usuario que recibe el libro

        Returns:
            bool: True si se prestó correctamente
        """
        if isbn not in self.libros or usuario_id not in self.usuarios:
            return False

        libro = self.libros[isbn]
        usuario = self.usuarios[usuario_id]

        return usuario.prestar_libro(libro)

    def devolver_libro(self, isbn: str, usuario_id: str) -> bool:
        """
        Devuelve un libro de un usuario.

        Args:
            isbn: ISBN del libro a devolver
            usuario_id: ID del usuario que devuelve el libro

        Returns:
            bool: True si se devolvió correctamente
        """
        if isbn not in self.libros or usuario_id not in self.usuarios:
            return False

        libro = self.libros[isbn]
        usuario = self.usuarios[usuario_id]

        return usuario.devolver_libro(libro)

    def buscar_libros(self, criterio: str = "", tipo: str = "titulo") -> List[Libro]:
        """
        Busca libros en el catálogo.

        Args:
            criterio: Texto a buscar
            tipo: Tipo de búsqueda ("titulo", "autor", "categoria")

        Returns:
            List[Libro]: Lista de libros que coinciden con la búsqueda
        """
        resultados = []
        criterio_lower = criterio.lower()

        for libro in self.libros.values():
            if tipo == "titulo" and criterio_lower in libro.titulo.lower():
                resultados.append(libro)
            elif tipo == "autor" and criterio_lower in libro.autor.lower():
                resultados.append(libro)
            elif tipo == "categoria" and criterio_lower in libro.categoria.lower():
                resultados.append(libro)

        return resultados

    def listar_libros_prestados_usuario(self, usuario_id: str) -> List[Libro]:
        """
        Obtiene la lista de libros prestados a un usuario específico.

        Args:
            usuario_id: ID del usuario

        Returns:
            List[Libro]: Lista de libros prestados al usuario
        """
        if usuario_id not in self.usuarios:
            return []

        return self.usuarios[usuario_id].listar_libros_prestados()

    def listar_todos_libros(self) -> List[Libro]:
        """
        Obtiene todos los libros de la biblioteca.

        Returns:
            List[Libro]: Lista completa de libros
        """
        return list(self.libros.values())

    def listar_libros_disponibles(self) -> List[Libro]:
        """
        Obtiene los libros disponibles para préstamo.

        Returns:
            List[Libro]: Lista de libros no prestados
        """
        return [libro for libro in self.libros.values() if not libro.prestado]

    def listar_libros_prestados(self) -> List[Libro]:
        """
        Obtiene todos los libros actualmente prestados.

        Returns:
            List[Libro]: Lista de libros prestados
        """
        return [libro for libro in self.libros.values() if libro.prestado]

    def obtener_estadisticas(self) -> Dict[str, int]:
        """
        Obtiene estadísticas de la biblioteca.

        Returns:
            Dict[str, int]: Diccionario con estadísticas
        """
        return {
            "total_libros": len(self.libros),
            "libros_disponibles": len(self.listar_libros_disponibles()),
            "libros_prestados": len(self.listar_libros_prestados()),
            "total_usuarios": len(self.usuarios)
        }

    def __str__(self) -> str:
        """Representación en cadena de la biblioteca."""
        stats = self.obtener_estadisticas()
        return f"{self.nombre}: {stats['total_libros']} libros, {stats['total_usuarios']} usuarios"


def main():
    """
    Función principal para demostrar el funcionamiento del sistema de biblioteca.
    """
    print("=== SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL ===\n")

    # Crear biblioteca
    biblioteca = Biblioteca("Biblioteca Municipal Digital")
    print(f"+ {biblioteca}\n")

    # Añadir libros
    print("[Libros] Anadiendo libros a la biblioteca...")
    libros_data = [
        ("Cien años de soledad", "Gabriel García Márquez", "Novela", "978-0-06-088328-7"),
        ("1984", "George Orwell", "Ciencia Ficción", "978-0-452-28423-4"),
        ("Don Quijote de la Mancha", "Miguel de Cervantes", "Clásico", "978-84-376-0494-7"),
        ("El Principito", "Antoine de Saint-Exupéry", "Infantil", "978-0-15-601219-5"),
        ("Sapiens", "Yuval Noah Harari", "Historia", "978-0-06-231609-7")
    ]

    for titulo, autor, categoria, isbn in libros_data:
        if biblioteca.añadir_libro(titulo, autor, categoria, isbn):
            print(f"  + Anadido: {titulo}")
        else:
            print(f"  - Error al anadir: {titulo}")

    print(f"\n[Estadisticas] Estadisticas iniciales: {biblioteca.obtener_estadisticas()}\n")

    # Registrar usuarios
    print("[Usuarios] Registrando usuarios...")
    usuarios_data = [
        ("Ana García", "USR001"),
        ("Carlos López", "USR002"),
        ("María Rodríguez", "USR003")
    ]

    for nombre, usuario_id in usuarios_data:
        if biblioteca.registrar_usuario(nombre, usuario_id):
            print(f"  + Registrado: {nombre} (ID: {usuario_id})")
        else:
            print(f"  - Error al registrar: {nombre}")

    print(f"\n[Estadisticas] Estadisticas despues de registrar usuarios: {biblioteca.obtener_estadisticas()}\n")

    # Realizar préstamos
    print("[Prestamos] Realizando prestamos...")
    prestamos = [
        ("978-0-06-088328-7", "USR001"),  # Cien años de soledad -> Ana
        ("978-0-452-28423-4", "USR002"),  # 1984 -> Carlos
        ("978-84-376-0494-7", "USR001"),  # Don Quijote -> Ana
        ("978-0-15-601219-5", "USR003"),  # El Principito -> María
    ]

    for isbn, usuario_id in prestamos:
        if biblioteca.prestar_libro(isbn, usuario_id):
            libro = biblioteca.libros[isbn]
            usuario = biblioteca.usuarios[usuario_id]
            print(f"  + Prestamo: '{libro.titulo}' -> {usuario.nombre}")
        else:
            print(f"  - Error en prestamo: ISBN {isbn} -> Usuario {usuario_id}")

    print(f"\n[Estadisticas] Estadisticas despues de prestamos: {biblioteca.obtener_estadisticas()}\n")

    # Listar libros prestados por usuario
    print("[Lista] Libros prestados por usuario:")
    for usuario_id, usuario in biblioteca.usuarios.items():
        libros_usuario = biblioteca.listar_libros_prestados_usuario(usuario_id)
        if libros_usuario:
            print(f"\n  {usuario.nombre}:")
            for libro in libros_usuario:
                print(f"    - {libro.titulo} (ISBN: {libro.isbn})")
        else:
            print(f"\n  {usuario.nombre}: Sin libros prestados")

    # Buscar libros
    print("\n[Busqueda] Busquedas en el catalogo:")

    # Búsqueda por título
    print("\n  Busqueda por titulo ('anos'):")
    resultados = biblioteca.buscar_libros("años", "titulo")
    for libro in resultados:
        print(f"    - {libro}")

    # Búsqueda por autor
    print("\n  Busqueda por autor ('George'):")
    resultados = biblioteca.buscar_libros("George", "autor")
    for libro in resultados:
        print(f"    - {libro}")

    # Búsqueda por categoría
    print("\n  Busqueda por categoria ('Novela'):")
    resultados = biblioteca.buscar_libros("Novela", "categoria")
    for libro in resultados:
        print(f"    - {libro}")

    # Devolver libros
    print("\n[Devoluciones] Devolviendo libros...")
    devoluciones = [
        ("978-0-06-088328-7", "USR001"),  # Cien años de soledad <- Ana
        ("978-0-15-601219-5", "USR003"),  # El Principito <- María
    ]

    for isbn, usuario_id in devoluciones:
        if biblioteca.devolver_libro(isbn, usuario_id):
            libro = biblioteca.libros[isbn]
            usuario = biblioteca.usuarios[usuario_id]
            print(f"  + Devolucion: '{libro.titulo}' <- {usuario.nombre}")
        else:
            print(f"  - Error en devolucion: ISBN {isbn} <- Usuario {usuario_id}")

    print(f"\n[Estadisticas] Estadisticas finales: {biblioteca.obtener_estadisticas()}")

    # Listar todos los libros disponibles
    print("\n[Disponibles] Libros disponibles actualmente:")
    disponibles = biblioteca.listar_libros_disponibles()
    for libro in disponibles:
        print(f"  - {libro}")

    print("\n=== FIN DE LA DEMOSTRACION ===")


if __name__ == "__main__":
    main()
