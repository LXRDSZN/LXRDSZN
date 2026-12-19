# Arquitectura del perfil

El README usa Markdown, tablas HTML de una columna e imágenes locales con textos alternativos. La cabecera y el pie de assets/branding sustituyen Capsule Render y Typing. Las tarjetas de tecnologías de assets/icons usan vectores locales de Simple Icons. El punto cian indica uso en proyectos y el violeta distingue la formación y los laboratorios. La procedencia consta en assets/icons/NOTICE.md. El contador Komarev se retiró para evitar rastreo y lecturas engañosas. GitHub y el correo son los canales profesionales.

## Datos

- scripts/profile.py usa Python 3.10+ con zona America/Mexico_City. Consulta sin credenciales la API pública de repositorios del propietario, incluidas bifurcaciones. Suma estrellas y agrupa los cinco lenguajes principales por número de repositorios según el campo language. Omite valores nulos solo en el desglose.
- overview.svg combina esas métricas con 365 fechas del calendario público de GitHub. La racha cuenta días consecutivos con actividad hasta hoy incluido, con límite de 365. Antes de la primera contribución del día puede marcar cero. activity.svg muestra las últimas 56 fechas de izquierda a derecha, escaladas al máximo del periodo. Las fechas de GitHub se conservan sin reinterpretar los eventos.
- El calendario público consultado arrojó 57 contribuciones frente a 335 en la tarjeta externa anterior. No se pudo establecer la causa de la diferencia. Se usa una única fuente para total, racha y barras.
- most-commit-language.svg y productive-time.svg proceden de GitHub Profile Summary Cards con tema Tokyo Night y UTC−6. Su muestra depende del proveedor. No se suman al calendario.
- snake.svg se inicializó desde la versión oscura de output. Platane/snk renueva la animación. Se conserva output sin escribir en ella. Los recursos viajan con la rama, incluso antes de la primera ejecución.

## Automatización

.github/workflows/profile.yml sustituye snake.yml y concentra las comprobaciones y la actualización diaria a las 12:23 UTC. Los PR relevantes solo validan con lectura. El disparo manual fuera de main también solo valida. En main, tras aprobación e integración, el segundo job puede escribir únicamente con contents: write y usa GITHUB_TOKEN. No hay disparador push, PAT ni despliegue con crazy-max. No se envían cambios si falla un paso o si no hay diferencias. Un avance concurrente de main rechaza el push sin forzar.

SHA resueltos mediante la API de GitHub para checkout v7.0.1 (firma verificada) y snk v3.5.0 (sin firma verificada). El generador comprueba HTTP, MIME y estructura antes de guardar las tarjetas. La disponibilidad de Summary Cards y el formato HTML del calendario siguen siendo dependencias de actualización. El lector solo necesita los archivos versionados.

Los diagramas de SITTI, JobHunter AI y Homelab resumen las tecnologías de cada proyecto. Las barras del resumen se escalan al lenguaje con más repositorios.
