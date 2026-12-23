# Assets del perfil

Las imágenes de `assets/` (portada, tarjeta Player 1, títulos de sección, modo baile y footer) son SVG animados que se generan con `build_assets.py`. No hace falta editarlos a mano.

## Regenerar las imágenes

Desde la raíz del repo:

```bash
python3 scripts/build_assets.py assets
```

Solo usa la librería estándar de Python, así que no hay que instalar nada.

## Qué se puede cambiar

| Quiero cambiar... | Dónde, en `build_assets.py` |
| --- | --- |
| Colores | Bloque `palette` al inicio (`PURPLE`, `PINK`, `CYAN`, etc.) |
| Nombre y subtítulo de la portada | Función `header()` |
| Datos de la tarjeta (clase, base, side quests) | Lista `rows` en `player()` |
| Barras de stats y sus valores | Lista `stats` en `player()` (valores de 0 a 1, 1 = MAX) |
| Títulos de las secciones | Diccionario `SECTIONS` |
| Textos del footer | Función `footer()` |

## Notas

- La fuente pixel (`FONT`) solo tiene mayúsculas sin tilde, números y algunos símbolos. Si un texto pixel lleva una letra que no existe, sale como espacio.
- Los sprites (gato, corazones, gemas) están dibujados como listas de texto: cada letra es un color de su `legend` y `.` es transparente.
- El mapa 3D y la serpiente **no** salen de este script: los generan los workflows de `.github/workflows/` todos los días.
