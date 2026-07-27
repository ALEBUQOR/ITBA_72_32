from lxml import etree
from pathlib import Path

# Ruta al archivo XML
archivo_xml = Path(__file__).parent.parent / "datos" / "datos.xml"
# Leer usando XPath
tree = etree.parse(archivo_xml)
# Buscar todos los productos con precio mayor a 50 usando XPath
productos_caros=tree.xpath("//producto[@precio > 50]/nombre/text()")

#Escribir con formato elegante automatico
root = etree.Element("catalogo")
item = etree.SubElement(root,"producto", precio="100")
item.text = "Monitor"

# Guardar a archivo
tree_out = etree.ElementTree(root)
tree_out.write("salida.xml", pretty_print=True, xml_declaration=True, encoding ="utf-8")
