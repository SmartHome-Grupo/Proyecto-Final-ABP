
# BD-Evidencia-6

Este directorio contiene el script SQL correspondiente a la Evidencia 6 del proyecto SmartHome. En cuanto al contenido, DML.sql es un Script completo que incluye la creación de tablas, inserción de datos iniciales (mínimo 10 registros por tabla) y consultas de verificación.

## Ejecución de los scripts en DBMS online (One Compiler)
Para esta evidencia utilizamos OneCompiler (MySQL):
🔗 https://onecompiler.com/mysql

### Crear la base de datos y tablas (DDL + DML)

1) Abrir el enlace a OneCompiler.
2) En el editor, eliminar el contenido existente.
3) Copiar y pegar todo el contenido del archivo script_smart_home.sql.
4) Ejecutar con el botón Run. 

Esto creará las tablas principales del sistema:

- Usuarios
- Dispositivos
- Automatizaciones
- RegistroActividad
- Usuarios_Dispositivos

Además, se cargarán los datos iniciales en cada una (mínimo 10 registros por tabla).

### Consultas de verificación 
El script incluye consultas de distintos tipos para validar el funcionamiento:

- Consultas simples:

    SELECT * FROM Usuarios;

    SELECT * FROM Dispositivos;

    SELECT * FROM Automatizaciones;

    SELECT * FROM RegistroActividad;
    
    SELECT * FROM Usuarios_Dispositivos;



- Consultas multitabla (JOIN):

    Relacionan usuarios, dispositivos y automatizaciones.

- Subconsultas:

Permiten obtener dispositivos y usuarios según condiciones específicas (por ejemplo, dispositivos encendidos o automatizaciones antes de cierto horario).


