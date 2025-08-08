import xml.etree.ElementTree as ET

# 1. Crear la etiqueta raíz
root = ET.Element("root")

# 2. Crear elementos hijos
child1 = ET.SubElement(root, "child1")
child1.text = "Contenido del primer hijo"

child2 = ET.SubElement(root, "child2")
child2.set("attribute", "valor")  # Añadir un atributo
child2.text = "Contenido del segundo hijo"

# 3. Crear un árbol XML
tree = ET.ElementTree(root)

# 4. Escribir el árbol XML a un archivo
with open("archivo.xml", "wb") as f:
    tree.write(f, encoding="utf-8", xml_declaration=True)

print("Archivo XML 'archivo.xml' creado exitosamente.")