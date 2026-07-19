════════════════════════════════════════════════════════════════════════════════
Transformar un problema financiero — Resolución de un caso de negocio real (Fintech)  ----  GUÍA DE USO
Manejo de Errores y Tolerancia a Fallos (Try-Except) con Persistencia Pickle y JSON
Curso: Fundamentos de software | CEIPA 
Integrantes del grupo: 
Juan Felipe Quintero 
Laura Sofia Venegas 
Juan Sebastian Pavas 
════════════════════════════════════════════════════════════════════════════════

DESCRIPCIÓN GENERAL 
───────────────────
Asegurar la robustez y escalabilidad del sistema financiero implementando el paradigma de Programación Orientada a Objetos (POO). El software aplica encapsulamiento, herencia y polimorfismo, e integra dos metodologías de serialización de datos: Persistencia Binaria (Pickle) y Persistencia Estructurada (JSON). Cuenta además con un menú interactivo y control estricto de excepciones mediante bloques try-except para detectar, aislar y recuperarse de errores de formato o inyecciones de datos corruptos sin detener la ejecución de la aplicación.

REQUISITOS 
──────────
• Python 3.8 o superior 
• Librerías: Estándares de Python (pickle, json, os — no requiere instalación de dependencias externas).

INSTALACIÓN DE DEPENDENCIAS
───────────────────────────
N/A

ARCHIVOS INCLUIDOS 
──────────────────
• transacciones_poo_v2.py         → Archivo principal con la lógica de Clases, Objetos, Menú interactivo y Try-Except.
• transacciones_corruptas.txt      → Archivo plano que simula la base de datos origen con registros válidos e inválidos.
• transacciones_persistentes.pkl   → Archivo binario generado mediante serialización con Pickle.
• transacciones_persistentes.json  → Archivo estructurado de texto legible generado mediante serialización JSON.
• leame.txt                        → Este archivo de documentación técnica.

CÓMO EJECUTAR LA APLICACIÓN 
───────────────────────────
1. Coloque el archivo de script `transacciones_poo_v2.py` y `transacciones_corruptas.txt` en el mismo directorio.
2. Inicie el programa desde la consola con el comando: python transacciones_poo_v2.py
3. Seleccione la Opción 1 del Menú Principal para realizar la primera lectura del archivo de texto, lo que validará las líneas y creará automáticamente los archivos de persistencia `.pkl` y `.json`.
4. En ejecuciones consecutivas, acelere el acceso usando la Opción 2 (Carga binaria rápida) o la Opción 3 (Carga estructurada legible JSON).

FUNCIONALIDADES
───────────────
• Arquitectura de Clases: Instanciación financiera de objetos a partir de la clase base TransaccionBase y sus derivadas TransaccionCredito y TransaccionDebito.
• Encapsulamiento Avanzado: Atributos declarados estrictamente privados (`__monto`, `__cliente_id`) legibles únicamente mediante descriptores `@property`.
• Polimorfismo Dinámico: El método `obtener_informacion()` adapta su salida visual (emojis y formato) según la naturaleza de la subclase del objeto.
• Serialización Dual: 
  - Pickle: Convierte y reconstruye el estado nativo exacto de los objetos en código binario de alta velocidad.
  - JSON: Mapea las propiedades de los objetos a diccionarios interoperables de texto plano legibles por humanos y otros sistemas externos.
• Resiliencia ante Fallos: Los bloques try-except interceptan inputs erróneos del menú, archivos faltantes, montos negativos o caracteres de texto corruptos en la columna de dinero.

FLUJO DE USO TÍPICO 
──────────────────
1. El usuario ejecuta el menú interactivo guiado por un bucle continuo `while True`.
2. Al seleccionar la opción de lectura, el código procesa línea por línea el archivo `transacciones_corruptas.txt`.
3. Si una línea tiene datos numéricos inválidos, el sistema captura un ValueError, lanza un aviso `[LOG ERROR]` en pantalla y continúa con la siguiente línea sin colapsar.
4. Los objetos validados se guardan tanto en formato binario (.pkl) como en texto (.json).
5. El usuario puede listar, filtrar o totalizar los montos directamente utilizando los datos reconstruidos desde cualquier formato de persistencia.

BASE DE DATOS 
─────────────
Para este proyecto se utiliza un archivo plano (`transacciones_corruptas.txt`) como entrada inicial y archivos de estado persistente (`.pkl` y `.json`) creados dinámicamente para simular el almacenamiento permanente en bases de datos modernas de Fintech.

Estructura de registro (separado por comas): 
[CLIENTE_ID],[TIPO_TRANSACCION],[MONTO] 

DATOS DE DEMOSTRACIÓN 
────────────────────
El archivo `transacciones_corruptas.txt` simula fallos reales de la siguiente forma:
C001,CREDITO,500000        <- Registro Válido (Instancia TransaccionCredito)
C002,DEBITO,120000         <- Registro Válido (Instancia TransaccionDebito)
C003,CREDITO,-45000        <- Omitido por Try-Except (ValueError: Monto negativo)
C004,DEBITO,texto_invalido <- Omitido por Try-Except (ValueError: Conversión float fallida)
C005                       <- Omitido por Try-Except (IndexError/TypeError: Columnas incompletas)
C006,DEBITO,85000          <- Registro Válido (Instancia TransaccionDebito)

ERRORES COMUNES Y SOLUCIONES
─────────────────────────────
P: ¿Por qué usar JSON si ya tenemos Pickle?
R: Pickle es nativo y rápido para Python, pero es binario y potencialmente inseguro. JSON permite exportar los datos financieros en texto plano estructurado que puede ser leído por plataformas web u otros lenguajes de programación.
P: Aparecen alertas de "[LOG ERROR]" en la terminal al presionar la Opción 1.
R: El sistema está funcionando según lo diseñado. Los bloques Try-Except están detectando las líneas corruptas añadidas intencionalmente en el TXT, aislándolas y protegiendo el resto de operaciones.
P: Escribí una opción incorrecta en el menú y el programa no se cerró.
R: El Try-Except del menú principal intercepta errores de tipo entrada (`ValueError`) para evitar caídas forzadas del sistema si el usuario digita letras en lugar de números.

CARACTERÍSTICAS ADICIONALES
────────────────────────────
✓ Código refactorizado al 100% bajo estándares de ingeniería y pilares POO.
✓ Doble capa de persistencia (Binaria + Textual estructurada).
✓ Validaciones lógicas financieras embebidas directo en el constructor.

════════════════════════════════════════════════════════════════════════════════
Versión: 3.0 | Fecha: Julio 2026 | Estado: Production Ready
═══════════════════════════════════════════════════════════════════════════════