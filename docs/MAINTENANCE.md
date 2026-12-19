# Mantenimiento

Desde la raíz, con Python 3.10+ y datos de zonas horarias instalados, ejecutar en una rama limpia:

```sh
python3 scripts/profile.py
python3 scripts/profile.py --refresh --links
git diff --check
git diff --stat
```

La primera orden valida los SVG sin red. La segunda descarga las tarjetas y comprueba los enlaces HTTPS. Revisar visualmente el resumen, la zona horaria y los gráficos. El correo se valida como destino mailto sin enviar mensajes. Snake se regenera en Actions. Para actualizar las acciones, cotejar la etiqueta y el SHA completo con el repositorio oficial antes de cambiar profile.yml.

Tras integrar con autorización, abrir Actions → Profile → Run workflow en main. Verificar ambos jobs y revisar el commit del bot si hubo cambios. Si falla el push, comprobar las reglas de protección sin desactivarlas. Si se exige PR, actualizar las tarjetas localmente y someterlas a revisión. Ante 403/429 revisar las cabeceras de cuota y esperar al restablecimiento. Ante KeyError revisar el calendario y sus atributos. Ante un SVG de error revisar el proveedor y conservar la última copia válida.

## Reversión

Antes de integrar basta con cambiar a main con el árbol limpio. El respaldo local backup/profile-original apunta a 0a604c3. Para recuperar una tarjeta, restaurar su ruta desde un commit validado con git restore --source y crear un commit de revisión. Para revertir tras integrar, desactivar temporalmente Profile, abrir una rama desde main y revertir el commit de integración con git revert (añadir -m 1 para un merge). Revisar los commits posteriores del bot y restaurar el workflow anterior y sus rutas de output en el mismo PR. Evitar reescribir el historial.
