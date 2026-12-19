# Auditoría del 19 de diciembre de 2026

Antes del rediseño, main y origin/main coincidían en 0a604c3. La API confirmó main y output (c705152). La copia local estaba limpia. Respaldo local en backup/profile-original. Los únicos archivos de main eran README.md, CODEOWNERS y .github/workflows/snake.yml. La regla global de propietario coincide con la cuenta sin distinguir mayúsculas.

Se solicitaron las URL originales con GET y se analizaron las respuestas SVG como XML, incluyendo títulos y textos disponibles. Se repitieron las consultas con otro agente HTTP.

| Componente | Resultado inicial y diagnóstico |
| --- | --- |
| Capsule Render | Ambas imágenes 200 image/svg+xml, XML válido. Dependencia prescindible. |
| Typing, Streak y Shields | 403 con urllib, 200 con agente curl en Typing, Streak y 33 insignias. Restricción dependiente del cliente, sin evidencia de caída general. Cuatro supuestos logros eran etiquetas constantes. |
| Stats, Top Languages y Activity Graph | 402 en las tres URL. Vercel devolvió DEPLOYMENT_DISABLED en ambos dominios. Cambiar el tema no recupera esos despliegues. |
| Summary Cards | Cuatro SVG válidos, 200. Productive Time indicaba UTC+8 por el parámetro del README. |
| Snake | Dos SVG válidos, 200 en raw. Cinco ejecuciones programadas recientes exitosas. El job podía escribir contenidos y publicaba dos veces al día y al cambiar main, con referencias mutables. |
| Komarev | 200, SVG válido. Cuenta cargas externas, sin garantía de visitantes únicos. Se retira el rastreo. |
| Contacto | GitHub, Facebook e Instagram dieron 200 HTML, sin acreditar titularidad por ese solo hecho. Se priorizan GitHub y el correo original. |

La API pública mostró 19 repositorios, incluido SITTI, que se documenta sin enlace por confidencialidad. JobHunter-AI respondió 404 sin autenticar. No se deduce si es privado o inexistente. Se revisaron los directorios raíz y README de Dotfiles-Pacman-Arch-Linux y parrot_bspwn. El segundo documenta instalación y atajos de escritorio, útil como referencia secundaria de Linux.

Sin 429 observados. La API informó entre 44 y 56 solicitudes restantes durante la primera muestra. La configuración administrativa de Actions devolvió 401. La consulta SSH no pudo autenticarse. Se verificaron ramas y ejecuciones por API pública.

## Entrega y pruebas

README.md actualizado en inglés. CODEOWNERS y output intactos. Se añadieron dos SVG de marca, cinco de estadísticas, scripts/profile.py, este diagnóstico, PROFILE_ARCHITECTURE.md y MAINTENANCE.md. El workflow profile.yml reemplaza snake.yml. La arquitectura detalla las fuentes y dependencias retiradas.

- Se regeneraron cuatro tarjetas con datos públicos y se comprobaron los tres enlaces HTTPS finales (200 HTML). El correo coincide con el original. No se envió correo.
- MarkdownIt detectó siete imágenes y cuatro enlaces. PyYAML leyó los dos jobs. Los siete XML pasaron la validación y la conversión con librsvg a 340 px. El validador rechazó HTML, un error de cuota y un script incrustado.
- Tras un timeout en Chromium se revisaron capturas locales de Firefox con Markdown convertido a HTML y CSS de prueba, a 360 px en claro y 900 px en oscuro. Se corrigió la transparencia de Snake y se verificó el contraste en móvil. A 0 y 7,5 segundos se observaron posiciones distintas. La vista real en GitHub y la ejecución remota del nuevo workflow siguen pendientes.
- Revisión manual del contenido y búsqueda de patrones de claves, tokens y direcciones internas sin hallazgos. No se incluyeron detalles de la infraestructura empresarial.
- Se recomienda fijar Dotfiles-Pacman-Arch-Linux y, para vacantes Linux, parrot_bspwn. Priorizar JobHunter AI cuando tenga una versión pública revisada. Mantener SITTI como descripción hasta confirmar autorización expresa de difusión.
