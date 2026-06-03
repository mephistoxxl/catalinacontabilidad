import codecs

with codecs.open('inventario/views.py', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("f\\'Stock insuficiente en origen.\\'", "f'Stock insuficiente en origen.'")
content = content.replace("f\\'Ocurrió un error.\\'", "f'Ocurrió un error.'")
content = content.replace("f\\'Ocurri un error.\\'", "f'Ocurrió un error.'")

with codecs.open('inventario/views.py', 'w', encoding='utf-8') as f:
    f.write(content)
