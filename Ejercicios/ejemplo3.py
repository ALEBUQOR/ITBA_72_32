import xmltodict
from pathlib import Path

# Ruta al archivo XML
archivo_xml = Path(__file__).parent.parent / "datos" / "datos.xml"
import xmltodict

# --- 1. LEER ---
with open(archivo_xml, 'r', encoding='utf-8') as f:
    data = xmltodict.parse(f.read())

# Como 'datos.xml' tiene varios productos, 'producto' es una lista de diccionarios.
# Opción A: Imprimir el nombre del primer producto ([0])
print("Primer producto:", data['catalogo']['producto'][0]['nombre'])

# Opción B: O recorrer todos los productos
print("\nTodos los productos:")
for prod in data['catalogo']['producto']:
    print(f"- {prod['nombre']}")


# --- 2. ESCRIBIR ---
mi_dict = {
    'catalogo': {
        'producto': {
            '@id': '201',  # Las '@' representan atributos XML
            'nombre': 'Teclado Mecánico',
            'precio': '80'
        }
    }
}

# Convertir el diccionario a string XML con sangría elegante
xml_string = xmltodict.unparse(mi_dict, pretty=True)

# Guardar en el nuevo archivo
with open('nuevo_dict.xml', 'w', encoding='utf-8') as f:
    f.write(xml_string)

print("\n¡Archivo 'nuevo_dict.xml' generado con éxito!")