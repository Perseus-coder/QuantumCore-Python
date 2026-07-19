import pickle
import json
import os

# -------------------------------------------------------------
# 1. ENCAPSULAMIENTO Y CLASES (POO)
# -------------------------------------------------------------
class TransaccionBase:
    def __init__(self, cliente_id, monto):
        # Atributos privados (Encapsulamiento)
        self.__cliente_id = cliente_id
        self.__monto = float(monto)
        self.__tipo = "GENERAL" 

    # Getters usando @property
    @property
    def cliente_id(self):
        return self.__cliente_id

    @property
    def monto(self):
        return self.__monto

    @property
    def tipo(self):
        return self.__tipo

    def obtener_informacion(self):
        return f"Cliente {self.cliente_id} / Monto: ${self.monto:,.2f}"

    # Método para facilitar la serialización a JSON
    def to_dict(self):
        return {
            "cliente_id": self.cliente_id,
            "tipo": self.tipo,
            "monto": self.monto
        }

class TransaccionCredito(TransaccionBase):
    def __init__(self, cliente_id, monto):
        super().__init__(cliente_id, monto)
        self._TransaccionBase__tipo = "CREDITO"

    # Polimorfismo
    def obtener_informacion(self):
        return f"💳 [CRÉDITO] Cliente {self.cliente_id} | Deuda incrementada: ${self.monto:,.2f}"


class TransaccionDebito(TransaccionBase):
    def __init__(self, cliente_id, monto):
        super().__init__(cliente_id, monto)
        self._TransaccionBase__tipo = "DEBITO"

    # Polimorfismo
    def obtener_informacion(self):
        return f"🏦 [DÉBITO] Cliente {self.cliente_id} | Saldo descontado: ${self.monto:,.2f}"


# -------------------------------------------------------------
# 2. LECTURA Y VALIDACIÓN (TRY-EXCEPT)
# -------------------------------------------------------------
def leer_y_almacenar_datos(nombre_archivo):
    lista_transacciones = []
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                partes = linea.strip().split(',')
                if len(partes) == 3:
                    cliente = partes[0]
                    tipo = partes[1].strip().upper()
                    monto = partes[2]

                    try:
                        # Validación extra: Evitar montos negativos
                        if float(monto) < 0:
                            raise ValueError("Monto negativo no permitido")

                        if tipo == 'CREDITO':
                            nueva_transaccion = TransaccionCredito(cliente, monto)
                        elif tipo == 'DEBITO':
                            nueva_transaccion = TransaccionDebito(cliente, monto)
                        else:
                            nueva_transaccion = TransaccionBase(cliente, monto)
                        
                        lista_transacciones.append(nueva_transaccion)
                    except ValueError as e:
                        print(f"[LOG ERROR] Línea omitida. Detalle: {e} en cliente {cliente}")
    except FileNotFoundError:
        print(f"❌ Error crítico: El archivo '{nombre_archivo}' no existe.")
    
    return lista_transacciones


# -------------------------------------------------------------
# 3. SERIALIZACIÓN Y PERSISTENCIA (PICKLE Y JSON)
# -------------------------------------------------------------
# --- PERSISTENCIA BINARIA (PICKLE) ---
def guardar_datos_binarios(lista, archivo_destino):
    try:
        with open(archivo_destino, 'wb') as archivo:
            pickle.dump(lista, archivo)
        print(f"💾 [PICKLE] Registros guardados exitosamente en '{archivo_destino}'.")
    except Exception as e:
        print(f"❌ Error al guardar datos binarios: {e}")

def cargar_datos_binarios(archivo_origen):
    try:
        with open(archivo_origen, 'rb') as archivo:
            lista = pickle.load(archivo)
        print(f"📂 [PICKLE] Datos persistentes cargados desde '{archivo_origen}'.")
        return lista
    except FileNotFoundError:
        print(f"ℹ️ No hay archivo de persistencia binaria ('{archivo_origen}').")
        return None

# --- PERSISTENCIA TEXTUAL E INTEROPERABLE (JSON) ---
def guardar_datos_json(lista, archivo_destino):
    try:
        # Convertimos la lista de objetos a una lista de diccionarios usando to_dict()
        lista_dicts = [t.to_dict() for t in lista]
        with open(archivo_destino, 'w', encoding='utf-8') as archivo:
            json.dump(lista_dicts, archivo, indent=4, ensure_ascii=False)
        print(f"📄 [JSON] Registros exportados exitosamente en '{archivo_destino}'.")
    except Exception as e:
        print(f"❌ Error al guardar datos en JSON: {e}")

def cargar_datos_json(archivo_origen):
    try:
        with open(archivo_origen, 'r', encoding='utf-8') as archivo:
            lista_dicts = json.load(archivo)
        
        lista_objetos = []
        for d in lista_dicts:
            tipo = d["tipo"].upper()
            if tipo == 'CREDITO':
                lista_objetos.append(TransaccionCredito(d["cliente_id"], d["monto"]))
            elif tipo == 'DEBITO':
                lista_objetos.append(TransaccionDebito(d["cliente_id"], d["monto"]))
            else:
                lista_objetos.append(TransaccionBase(d["cliente_id"], d["monto"]))
        
        print(f"📂 [JSON] Datos persistentes cargados desde '{archivo_origen}'.")
        return lista_objetos
    except FileNotFoundError:
        print(f"ℹ️ No hay archivo de persistencia JSON ('{archivo_origen}').")
        return None
    except Exception as e:
        print(f"❌ Error al cargar datos JSON: {e}")
        return None


# -------------------------------------------------------------
# 4. FUNCIONES DE PROCESAMIENTO
# -------------------------------------------------------------
def calcular_monto_total(lista_transacciones):
    return sum(t.monto for t in lista_transacciones)

def filtrar_por_tipo(lista_transacciones, tipo_a_filtrar):
    return [t for t in lista_transacciones if t.tipo == tipo_a_filtrar]


# -------------------------------------------------------------
# 5. MENÚ INTERACTIVO PRINCIPAL
# -------------------------------------------------------------
def menu_principal():
    NOMBRE_TXT = "transacciones_corruptas.txt"
    ARCHIVO_BINARIO = "transacciones_persistentes.pkl"
    ARCHIVO_JSON = "transacciones_persistentes.json"
    datos_en_memoria = []

    while True:
        print("\n" + "="*50)
        print("   SISTEMA BANCARIO FINTECH - MENÚ DE OPCIONES")
        print("="*50)
        print("1. Leer TXT original (Validar y Generar .pkl y .json)")
        print("2. Cargar datos desde Persistencia Binaria (.pkl)")
        print("3. Cargar datos desde Persistencia JSON (.json)")
        print("4. Mostrar todas las transacciones en memoria")
        print("5. Filtrar transacciones por tipo (CREDITO/DEBITO)")
        print("6. Ver monto total procesado")
        print("7. Salir del sistema")
        print("="*50)

        try:
            opcion = int(input("Seleccione una opción (1-7): "))
        except ValueError:
            print("\n❌ Error: Por favor, ingrese un número válido.")
            continue

        if opcion == 1:
            print("\n--- PROCESANDO ARCHIVO TXT ---")
            nuevos_datos = leer_y_almacenar_datos(NOMBRE_TXT)
            if nuevos_datos:
                datos_en_memoria = nuevos_datos
                print(f"✅ Se cargaron {len(datos_en_memoria)} registros válidos en la RAM.")
                # Guardamos en ambos formatos para demostrar dualidad de persistencia
                guardar_datos_binarios(datos_en_memoria, ARCHIVO_BINARIO)
                guardar_datos_json(datos_en_memoria, ARCHIVO_JSON)
            
        elif opcion == 2:
            print("\n--- CARGANDO PERSISTENCIA BINARIA (PICKLE) ---")
            datos_cargados = cargar_datos_binarios(ARCHIVO_BINARIO)
            if datos_cargados:
                datos_en_memoria = datos_cargados
                print(f"✅ {len(datos_en_memoria)} objetos reconstruidos en la RAM.")

        elif opcion == 3:
            print("\n--- CARGANDO PERSISTENCIA TEXTUAL (JSON) ---")
            datos_cargados = cargar_datos_json(ARCHIVO_JSON)
            if datos_cargados:
                datos_en_memoria = datos_cargados
                print(f"✅ {len(datos_en_memoria)} objetos reconstruidos desde JSON en la RAM.")

        elif opcion == 4:
            if not datos_en_memoria:
                print("\n⚠️ No hay datos cargados en la RAM. Use las opciones 1, 2 o 3 primero.")
            else:
                print(f"\n--- LISTADO DE TRANSACCIONES ({len(datos_en_memoria)}) ---")
                for t in datos_en_memoria:
                    print(t.obtener_informacion())

        elif opcion == 5:
            if not datos_en_memoria:
                print("\n⚠️ No hay datos cargados en la RAM.")
            else:
                tipo_buscado = input("\nIngrese tipo a filtrar (CREDITO o DEBITO): ").strip().upper()
                if tipo_buscado in ["CREDITO", "DEBITO"]:
                    resultados = filtrar_por_tipo(datos_en_memoria, tipo_buscado)
                    print(f"\n--- RESULTADOS DE FILTRADO ({len(resultados)}) ---")
                    for r in resultados:
                        print(r.obtener_informacion())
                else:
                    print("❌ Tipo inválido. Intente de nuevo.")

        elif opcion == 6:
            if not datos_en_memoria:
                print("\n⚠️ No hay datos cargados en la RAM.")
            else:
                total = calcular_monto_total(datos_en_memoria)
                print(f"\n💰 Monto Total Acumulado Válido: ${total:,.2f}")

        elif opcion == 7:
            print("\n👋 ¡Sistema cerrado con éxito! Que tenga un gran día.")
            break
        else:
            print("\n❌ Opción fuera de rango (1-7).")

if __name__ == "__main__":
    menu_principal()
