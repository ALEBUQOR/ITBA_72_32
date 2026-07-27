import xml.etree.ElementTree as ET
from pathlib import Path
# Ruta al archivo XML
archivo_xml = Path(__file__).parent.parent / "datos" / "datos.xml"

# --- LEER ---
#tree = ET.parse('datos.xml') # si estuviera en el mismo lugar que ejemplo1.py
tree = ET.parse(archivo_xml)
root = tree.getroot()

# Recorrer elementos
for producto in root.findall('producto'):
    nombre = producto.find('nombre').text
    precio = producto.attrib.get('precio')
    print(f"{nombre}: ${precio}")

# --- ESCRIBIR ---
nuevo_root = ET.Element('catalogo')
item = ET.SubElement(nuevo_root, 'producto', id='101')
item_nombre = ET.SubElement(item, 'nombre')
item_nombre.text = 'Laptop'

# Guardar a archivo
nuevo_tree = ET.ElementTree(nuevo_root)
ET.indent(nuevo_tree, space="  ")  # Para dar formato/indentación (Python 3.9+)
nuevo_tree.write('nuevo_catalogo.xml', encoding='utf-8', xml_declaration=True)