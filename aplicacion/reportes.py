"""Funciones para consultar reportes y contenidos aplicados del curso."""


def generar_comparativa():
    return (
        "COMPARATIVA DE LENGUAJES\\n\\n"
        "Python: sintaxis sencilla; útil para prototipos, automatización y escritorio.\\n"
        "C#: aplicaciones empresariales y plataforma .NET.\\n"
        "Java: sistemas empresariales y aplicaciones multiplataforma.\\n"
        "JavaScript: páginas web interactivas y aplicaciones web.\\n\\n"
        "RURAL-P utiliza Python y Tkinter porque permiten crear una aplicación "
        "de escritorio sencilla y fácil de mantener.\\n\\n"
        "Herramientas: Visual Studio Code o PyCharm. La depuración permite "
        "revisar variables y ejecutar el programa paso a paso.\\n"
        "Los módulos y paquetes organizan el proyecto; requirements.txt "
        "registra la biblioteca necesaria para generar PDF."
    )


def generar_resumen_calidad():
    return (
        "CALIDAD DEL CÓDIGO Y REFACTORIZACIÓN\\n\\n"
        "Código limpio: nombres claros, funciones cortas y formato uniforme.\\n"
        "Refactorización: mejorar la organización sin cambiar el resultado.\\n"
        "Responsabilidad única: cada función realiza una tarea concreta.\\n"
        "SOLID: principios para reducir el acoplamiento y facilitar cambios.\\n"
        "TDD: escribir pruebas, ejecutar, corregir y volver a probar.\\n"
        "Git: registra cambios mediante commits; cada commit debe explicar "
        "un cambio concreto.\\n"
        "RURAL-P aplica estas ideas con módulos, validaciones reutilizables "
        "y pruebas unitarias."
    )
