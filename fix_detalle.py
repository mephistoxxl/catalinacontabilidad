import codecs

lines = codecs.open('inventario/models.py', 'r', 'utf-8').readlines()
start = -1
for i, line in enumerate(lines):
    if 'class DetalleMovimiento(models.Model):' in line:
        start = i
        break

if start != -1:
    for i in range(start, start + 20):
        if 'cantidad = models.IntegerField()' in lines[i]:
            lines.insert(i, '    lote = models.ForeignKey("Lote", on_delete=models.SET_NULL, null=True, blank=True, help_text="Lote afectado")\n')
            break

    codecs.open('inventario/models.py', 'w', 'utf-8').writelines(lines)
    print("Added lote to DetalleMovimiento")
else:
    print("Class DetalleMovimiento not found")
