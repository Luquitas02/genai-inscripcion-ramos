# Auditoría del Deliverable 4

Escrito el 29 de noviembre de 2026, antes de entregar en Canvas (plazo: 30 de noviembre, 23:59).

## Para qué

Revisar todo el D4 antes de entregarlo, para encontrar errores que se hayan pasado y ver qué se
puede mejorar. Revisamos el documento técnico (`poster/Deliverable_4.pdf` y su `.tex`), el README,
el repositorio, el adaptador en Hugging Face y el video. El D1, el D2 y el D3 sacaron 7, y en el D3
la nota se perdió sobre todo en un criterio que una auditoría a tiempo habría señalado.

## Objetivos

- Que cada cifra del PDF y del README salga de un archivo del repositorio y esté bien.
- Que cada exigencia del enunciado (`Material del curso/Deliverable_4.pdf`) tenga su evidencia y
  que se sepa dónde está.
- Que un lector externo pueda reproducir lo que muestra el video siguiendo solo el README.
- Que cada desviación del protocolo (`PROTOCOLO_D4.md`) esté declarada.
- Que el equipo pueda defender cada frase del PDF en la presentación del 3 y 4 de diciembre.

## Lo que no se hace

- No se cambian resultados ni se vuelve a correr la prueba sellada. Ya se usó una vez, y cualquier
  cambio al sistema medido con ella quedaría sesgado.
- No se reentrena ni se tocan los prompts, salvo que un hallazgo lo exija. En ese caso se le
  explica a Lucas antes, con lo que cuesta y lo que arriesga, y se mide con casos sellados nuevos.
- No se redacta para "sonar mejor" si eso agrega afirmaciones sin respaldo.

## Restricciones

- Plazo: 30 de noviembre, 23:59. Las correcciones deberían cerrarse la tarde del 30, con margen.
- El PDF debe seguir en una página, vertical y compilado desde LaTeX. Lucas lo compila en Overleaf.
- Regla de redacción del curso: el texto no puede leerse como escrito por IA (ver la memoria
  del proyecto con la lista de marcas).
- El adaptador publicado (revisión `99262ad`) no se cambia. Es el que produjo los resultados.

## Enfoques considerados

| | cómo | a favor | en contra |
|---|---|---|---|
| A | Claude revisa todo solo | barato | escribió casi todo el D4 y tiende a leer lo que quiso decir |
| B | todo con revisores independientes | sin ese sesgo, como en el D2 y el D3 | sus errores llegan con la misma seguridad que sus aciertos, y las revisiones exactas se hacen mejor con código |
| **C** | **mixto** | **revisiones exactas con código, juicio con revisores a ciegas, y todo hallazgo verificado** | **más largo que A** |

Lucas dejó el cómo a criterio de Claude. Se eligió C.

## Qué se revisa

### Revisiones exactas (Claude, con código)

1. **Cifras.** Recalcular desde los archivos crudos cada número del PDF y del README: tabla de
   resultados, McNemar, tokens por caso, período bien leído, conteos de datos, revisión a mano,
   lector a ciegas, separación, configuración y tiempos del entrenamiento, pérdidas por época.
2. **Exigencias del enunciado.** Una tabla con cada "must" del enunciado y la rúbrica, y la
   evidencia (archivo y línea). Hallazgo ya conocido: el enunciado pide nombrar el modelo que
   generó los datos, y el PDF dice solo "subagentes de Claude (Anthropic)". El modelo exacto no
   quedó registrado en el repositorio. Hay que buscarlo en los registros de sesión del 24 y 25
   de noviembre.
3. **Reproducción desde una copia limpia.** Clonar el repositorio de GitHub en una carpeta nueva y
   correr los comandos del README. Abrir sin sesión los links (GitHub, Hugging Face, YouTube y
   los de Colab). Comprobar que el sha256 del adaptador de Hugging Face coincide con el registrado.
4. **Protocolo.** Comparar `PROTOCOLO_D4.md` con lo que se hizo y listar cada desviación. Algunas
   ya conocidas: la prueba quedó en 239 casos y no en 240, Claude vio el redactado sellado 3, y
   la plantilla 34 se parece a un par de entrenamiento. Revisar que cada una esté declarada.
5. **Contenido del repositorio.** El script de entrenamiento, los datos o el script que los
   rehace, el link al adaptador, un prompt por agente en archivo versionado, las trazas de la
   prueba, la del caso de falla y la del video.

### Revisiones de juicio (3 revisores independientes)

Reciben los archivos y la rúbrica, no las conclusiones de Claude.

6. **Profesor.** Pone nota a cada criterio de la rúbrica (6 de 10 puntos) y dice qué falta para
   el puntaje completo.
7. **Adversario.** Busca afirmaciones que los datos no sostienen, comparaciones injustas y
   explicaciones alternativas, y arma las 10 preguntas más difíciles para la defensa.
8. **Redacción.** Marca frases del PDF y del README con las marcas de texto de IA de la regla del
   curso, y frases que el equipo no sabría explicar.

## Cómo se procesa cada hallazgo

1. Claude lo verifica contra los archivos. Si no se sostiene, se descarta y se dice por qué.
2. Se clasifica como **error** (algo falso o que falta y la rúbrica exige), **riesgo de nota**
   (cierto, pero débil o poco claro) o **mejora** (opcional).
3. Se le presenta a Lucas en una lista corta, primero los errores, con la corrección propuesta.
   Lucas decide qué se corrige.
4. Claude corrige el `.tex` y el README. Lucas recompila en Overleaf. Claude revisa el PDF nuevo
   (una página, links, cifras) y lo guarda como `poster/Deliverable_4.pdf`.
5. Cada hallazgo y su decisión quedan registrados al final de este archivo.

## Lo que queda a criterio de quien ejecuta

El orden de las revisiones exactas, las herramientas para recalcular, y cómo se redacta cada
encargo a los revisores. Una condición: los tres revisores corren en paralelo y sin ver este
archivo.

## Plan de ejecución

Lo ejecuta Claude en esta sesión. Los revisores son subagentes nuevos. Los scripts de
verificación van al scratchpad de la sesión, no al repositorio, salvo que un hallazgo los
necesite como evidencia.

Constantes que valen para todas las tareas:
- Commit del PDF auditado: `ce1bebb`. Adaptador: `Lss02/phi35-mini-interprete-inscripcion-lora`,
  revisión `99262ad193b13a1736601dcb48716e05b033bf63`, sha256 `2a88dfd0…c052`.
- Fuente de verdad de las cifras: `resultados/prueba_d4/` y `resultados/entrenamiento_d4/`
  y `datos/entrenamiento_d4/`, no el `.tex` ni este archivo.
- Los revisores no reciben este archivo ni conclusiones de Claude.

Lo más probable que se escape (se cubre en la tarea indicada):
- Una cifra del PDF que salió de una corrida anterior o de otra definición (tarea 2).
- Un link que funciona con la sesión iniciada y no sin ella (tarea 4).
- Un comando del README que solo funciona con archivos que no están en GitHub (tarea 4).
- Una desviación del protocolo que el PDF no menciona (tarea 5).
- Un hallazgo de revisor que suena bien y es falso (tarea 7).

### Tarea 1 · Lanzar los tres revisores, en paralelo y en segundo plano

- [ ] Profesor: recibe el enunciado (`Material del curso/Deliverable_4.pdf`), el PDF y el `.tex`,
  el README y acceso al repositorio. Entrega nota por criterio (0 a 10) con la razón y lo que
  falta para 10, citando archivo y línea.
- [ ] Adversario: lo mismo más `PROTOCOLO_D4.md`, `PLAN_D4.md` y `resultados/analisis_d4.json`.
  Entrega afirmaciones sin respaldo (frase del PDF, por qué, qué dato la contradice) y las 10
  preguntas más difíciles para la defensa.
- [ ] Redacción: recibe el `.tex`, la sección D4 del README y la lista de marcas de la regla del
  curso. Entrega cada frase marcada, la marca y una reescritura en prosa llana.
- Hecho cuando: los tres informes llegaron.

### Tarea 2 · Recalcular las cifras

- [ ] Extraer del `.tex` cada número con su frase (script que lista los números del cuerpo).
- [ ] Recalcular cada uno desde los archivos fuente: tabla de 6 filas por bloque, McNemar
  (26/1, p = 4,2e-7; 11/1, p = 0,006), 18 de 26 en inscrita_actual, tokens por caso (3.296 y
  6.130), período del Intérprete (239, 212, 227), estricto (220, 184), conteos de datos
  (1.199/150/60/20, 1.429, 1.286/143), 1.260 de 1.260 y 1.242 de 1.260, 21 subagentes,
  revisión a mano (7/60, 0/60, 4), separación (0,848, 7,3 % y 8,5 %), configuración (rango 16,
  alpha 32, dropout 0,05, 25,2 M parámetros, lr 2e-4, 3 de calentamiento, batch 2×4, 322 pasos,
  114 min, 3,6 GB), pérdidas por época (0,0127 y 0,0113), piloto (52/60, 55/60), D3 (403 casos,
  34 errores, 14/8/11), 4.031 tokens, 20 de 60, 52 de 129.
- Hecho cuando: cada número tiene "coincide" o "no coincide" con el archivo y la cuenta.

### Tarea 3 · Exigencias del enunciado

- [ ] Tabla: cada exigencia de las secciones 2, 3 y 4 del enunciado, con la evidencia (archivo y
  línea) o "falta".
- [ ] Buscar el modelo exacto de los subagentes redactores en los registros de sesión de
  Claude Code del 24 y 25 de noviembre (`~/.claude/projects/*/` con sus `subagents/`, campo
  `model`). Hecho cuando: se sabe el modelo, o se sabe que no se puede saber.

### Tarea 4 · Reproducción desde una copia limpia

- [ ] Clonar GitHub en el scratchpad y correr los 5 comandos sin GPU del README. Esperado: las
  salidas de esta sesión (demo `TODO EN ORDEN`, análisis con 224/199/214, piloto 52/48,
  separación 0,848).
- [ ] Revisar que cada archivo que nombra el README exista en el clon.
- [ ] Abrir sin sesión: el repositorio, el adaptador (archivos y ficha), el video y los tres
  links de Colab del README. Bajar `adapter_model.safetensors` en la revisión fija y comparar
  su sha256.

### Tarea 5 · Protocolo

- [ ] Leer `PROTOCOLO_D4.md` punto por punto y anotar lo que se hizo distinto, con la evidencia.
- [ ] Para cada desviación: ¿está declarada en el PDF, en el README o en `PLAN_D4.md`?

### Tarea 6 · Contenido del repositorio

- [ ] Comprobar: script de entrenamiento, datos o script que los rehace, link al adaptador,
  un prompt por agente versionado, trazas de la prueba sellada (las 6 filas), traza del caso de
  falla y del video, y que nada de lo necesario esté solo en `.gitignore` o sin commit.

### Tarea 7 · Consolidar y presentar

- [ ] Juntar los hallazgos de las tareas 2 a 6 y de los revisores. Verificar cada hallazgo de
  revisor contra los archivos y descartar los falsos, anotando por qué.
- [ ] Clasificar en error, riesgo de nota y mejora, y proponer la corrección de cada uno.
- [ ] Registrar todo abajo y mostrarle a Lucas la lista, primero los errores.
- Hecho cuando: Lucas decidió qué se corrige. Las correcciones siguen el punto 4 de "Cómo se
  procesa cada hallazgo".

## Registro de hallazgos

### Revisiones exactas (29 nov, tarde)

**Lo que está bien, verificado:**
- Tabla de resultados, McNemar (26/1, p = 4,17e-7; 11/1, p = 0,0063), 18 de 26 en
  `_c_inscrita_actual`, estricto (220, 184, 204, 63), período del Intérprete (239, 212, 227):
  `analisis_d4.py` desde un clon limpio de GitHub (`b5efba8`) da lo mismo que el PDF.
- Tokens por caso: D4 3.296,0, control 6.130,0 (D3 3.238,9), promedios de `tokens_total` en los
  `.raw.jsonl` de la prueba.
- Configuración (`resultados/entrenamiento_d4/entrenamiento/config.json`): rango 16, alpha 32,
  dropout 0,05, lr 2e-4 lineal con 3 de calentamiento (`entrenar_d4.py:86`), batch 2×4, 322
  pasos, 6.816,9 s = 114 min, 3,57 GB, T4, 25.165.824 parámetros entrenables. Pérdida de
  validación 0,0127 y 0,0113, piloto 55/60 en las dos épocas (`eleccion_epoca.json`).
- Datos: 1.199 prosa, 150 plantilla, 60 revisión, 20 sin ramo; 1.286 y 143 (metadatos de los
  pares). 21 lotes redactados. 18 desacuerdos del lector, o sea 1.242 de 1.260.
- Separación: 0,848, 7,3 % y 8,5 % (`separacion_d4.py`, mismos valores que `separacion.json`).
- 34 errores del D3 en 330 casos de prueba (`origen_errores_d4.py`: 18 + 16).
- Protocolo: sha256 de los datos de entrenamiento coincide; las 3 corridas usaron los hashes de
  prompt congelados; protocolo (`ceadb14`, 28 nov 12:51) y análisis (`a1922f7`, 13:52) antes de
  los resultados (`be657c8`, 19:00); la prueba cargó el adaptador desde HF en `99262ad` con el
  sha256 comprobado (`corrida.json`).
- Hugging Face: público, sin acceso restringido, HEAD `99262ad`, sha256 del adaptador
  `2a88dfd0…` igual al registrado. La ficha coincide con el PDF.
- Links sin sesión: GitHub, HF, video (título correcto), los tres notebooks de Colab.
- README desde el clon: `demo_d4.py --pruebas` TODO EN ORDEN, análisis, piloto 52/48, trazas.
  Todos los archivos que nombra existen.
- Repositorio: script de entrenamiento, datos y su generador, prompts versionados (con
  cabecera de versión), trazas de las 3 filas de agentes, del caso de falla y del video.

**Hallazgos:**

| # | tipo | hallazgo | evidencia |
|---|---|---|---|
| E1 | error | El enunciado exige nombrar el modelo que generó los datos. El PDF dice "subagentes de Claude (Anthropic)". Los 30 subagentes (21 redactores de entrenamiento, 3 de la prueba, 1 de sin ramo, 5 lectores) usaron `claude-opus-5-5`, Claude Opus 5.5. | registros de la sesión `64d35b93` del 24 y 25 nov, campo `model` |
| E2 | error | El PDF dice que en la primera revisión "7 de 60 tenían apodos que un estudiante no usaría, con la etiqueta bien copiada". Joaquín las marcó "incorrecta": 4 por apodo ("estratégica", "calidad") y 3 por "no se entiende, está mal redactado". La regla de 2 o más incorrectas se activó y se cumplió con la segunda muestra. El PDF no dice que la regla se activó. | `revision_manual/REVISION_JOAQUIN.xlsx`, `PLAN_D4.md` registro del 25 nov |
| E3 | error | El README dice "Con 40 ejemplos el prompt pasa los 4.096 tokens". El prompt mide 4.031; el límite se pasa al generar (así lo dice el PDF). | `PLAN_D4.md:394`, `.tex` |
| R1 | riesgo | El PDF da 14 + 8 + 11 de los 34 errores del D3 y omite 1 del Verificador. La suma no calza a la vista. | `PLAN_D4.md:45-50` |
| R2 | riesgo | "1.260 de 1.260" no se explica (1.200 de prosa y 60 de revisión antes de descartar 1). | `PLAN_D4.md:361` |

### Revisores (verificados por Claude)

| # | tipo | hallazgo | evidencia |
|---|---|---|---|
| E4 | error | Caso de falla: "El ajuste enseñó al Intérprete a corregirse cuando lo rechazan, y por eso un rechazo equivocado lo arrastra" es falso. El D3 y el control siguen el mismo camino en el redactado 18. Además, los datos traían 30 turnos de revisión cuya respuesta correcta era mantener la lectura (16 de período, 14 de ramo), y el adaptador no lo aprendió. El redactado 129 (período) falla igual. | `analisis_d4.py` (caso de falla), metadatos de los 60 pares de revisión, `.raw.jsonl` del D4 |
| E5 | error | "Phi-3.5 pasa su límite de 4.096" es impreciso. El contexto de Phi-3.5-mini es 131.072 (`max_position_embeddings`); 4.096 es `original_max_position_embeddings`, donde LongRoPE cambia de escala. La basura al cruzarlo fue real en nuestra configuración. | `config.json` de la revisión `2fe1924` |
| E6 | error | "[El control] ve en el prompt los datos que el ajuste ve en los pesos": el control ve 27 ejemplos y el ajuste 1.286. | `PROTOCOLO_D4.md:53-56` (la frase viene de ahí) |
| R3 | riesgo | "El prompting ya llegó a su límite" choca con el control, que mejora al D3 (22 a 7, p = 0,008). | `analisis_d4.json` |
| R4 | riesgo | "Leyó bien el período en los 239 casos ... y el ramo y el período juntos en 220": 239 es la primera salida del Intérprete y 220 es el estricto del sistema completo (el ramo lo decide B). Mezcla dos mediciones. | `analisis_d4.py` |
| R5 | riesgo | E2 sigue abierto y el PDF no lo dice: 14 de los 15 errores del D4 son de ramo (edo ×3, PCP ×2, cálculo 3 ×3, evapro, 5 ambiguos de plantilla); solo 1 de período (129). El PDF da "no entiende apodos como evapro" como motivo del ajuste. | `.raw.jsonl` del D4 |
| R6 | riesgo | Separación: no hay fuga de casos, pero sí cercanía de distribución (mismo redactor; "segundo semestre" en 45 pares de entrenamiento; 11 de las 22 ganancias en redactados la contienen, según el adversario). Falta una línea en Límites. | metadatos de entrenamiento |
| R7 | riesgo | La categoría "suena raro pero se entiende" y la regla de la segunda muestra se crearon después de ver la primera. Está en `PLAN_D4.md` y no en el PDF. Se cubre con la corrección de E2. | `PLAN_D4.md` registro del 25 nov |
| M1 | mejora | Que Claude vio el redactado sellado 3 está declarado solo en `PLAN_D4.md`. | `PLAN_D4.md` |
| E2b | error | Amplía E2. La regla escrita antes de la revisión decía "si hay 2 o más etiquetas mal en los 60, se revisan 60 más **y se corrige la instrucción antes de entrenar**". Se revisaron 60 más, pero la instrucción no se corrigió, y los 7 pares marcados como incorrectos (ids 166, 274, 590, 785, 791, 934, 1095) siguen en los datos. | `scripts/lector_entrenamiento_d4.py:13-14`, metadatos `id_ent` |
| R8 | riesgo | Las curvas de pérdida en escala lineal hasta 0,6 no se leen: la pérdida cae en ~10 pasos y la validación queda plana. | `poster/curvas_d4.png` |
| R9 | riesgo | El D3 saca 199/239 (83 %) aquí y 164/180 en la réplica del D3. Falta una línea que diga que esta prueba concentra los casos donde decide el período (120 de 179 redactados), para que no parezca que el D3 empeoró. | `PROTOCOLO_D4.md:71` |
| R10 | riesgo | No se dice qué pasó con los 18 desacuerdos del lector. | `lector/desacuerdos.json` |
| M2 | mejora | La división 14 / 8 / 11 de los errores del D3 es una clasificación a mano (en `PLAN_D4.md`); ningún script la emite con los ids. | `origen_errores_d4.py` da B1/B2/A/C |
| M3 | mejora | Cabecera de la tabla sin n por subbloque redactado (60/60/59). | `.tex` |
| D1 | descartado | "Repositorio desordenado (.bak, zip, Captura.PNG)": esos archivos están solo en la carpeta local; ninguno está en git (`git ls-files`). | |

### Decisión y correcciones (29 nov, tarde)

Lucas decidió corregir todo (E1 a E6, R1 a R10, M1 a M3). Sin cambios de resultados, sistema,
datos ni adaptador. Aplicado en el `.tex` y en el README:

- E1: Claude Opus 5.5 (`claude-opus-5-5`) nombrado como redactor de entrenamiento y de prueba y
  como lector.
- E2, E2b, R7: la revisión a mano descrita como fue (7 incorrectas: 4 apodos y 3 mal redactadas),
  la regla previa que pedía corregir la instrucción, que no se corrigió, y que los 7 pares siguen.
- E3, E5: "pasa de 4.096, donde Phi-3.5 cambia la escala de posiciones (LongRoPE)".
- E4: caso de falla reescrito con la traza (dos rechazos), el D3 y el control igual, los 30
  turnos de "mantener" que no se aprendieron, y el redactado 129.
- E6, R3: el control ve 27 ejemplos y el ajuste 1.286; "mostrar más ejemplos ayuda" (22 a 7,
  p = 0,008); se quita "el prompting ya llegó a su límite".
- R1: 14 + 8 + 11 + 1 del Verificador = 34.
- R2, R10: 1.260 mensajes de prosa y revisión; de los 18 desacuerdos se quitó 1 (id 1135) y 17
  quedaron.
- R4: primera lectura del Intérprete (239/239) separada del estricto del sistema (220).
- R5, R6, M1: límites nuevos (vocabulario compartido, E2 abierto, redactado sellado 3 visto).
- R8: `scripts/curvas_d4.py` rehace la figura en escala logarítmica con media móvil; el texto
  dice que en la época 2 la pérdida de entrenamiento baja a ~0,002 y la de validación casi no
  cambia.
- R9, M3: por qué el D3 saca 83 % aquí; n de cada subbloque en la cabecera de la tabla.
- M2: la división 14/8/11/1 queda citada a `PLAN_D4.md`; no se escribió un script nuevo.
- Redacción: se aplicaron los puntos del revisor que coinciden con lo anterior, más E1/E2
  definidos, "v4, la versión final del D3", "estricto" definido en el README y el caso "edo"
  explicado.

`PROTOCOLO_D4.md` conserva la frase "ve en el prompt los mismos datos" porque es el protocolo
registrado antes de entrenar y no se edita. El PDF corregido es el que vale.
Compilado con tectonic: una página.

### Segunda pasada, sección por sección (29 nov, noche)

Pedida por Lucas antes de recompilar. Contra el enunciado, la coherencia y lo que se puede
verificar:

- Error: "La identificación del ramo quedó igual" (límites). El D4 acierta el ramo en 221 de 239
  y el D3 en 213 (arregla 9, rompe 1). Corregido con las dos cifras.
- Error: el piloto atribuía al Intérprete "no entiende apodos como evapro". En la traza del piloto
  el Intérprete copia "evapro" bien y falla la búsqueda. De los 8 errores del D3 en el piloto, 5
  son del Intérprete (4 de período, 1 de mención: "edo" entregado como "álgebra II") y 3 de la
  búsqueda o del Resolvedor. Corregido en el PDF y el README.
- Lector a ciegas: recibe el mensaje y la lista de 61 ramos, no "solo el mensaje".
- "Colab gratuita" no verificado: se quita "gratuita".
- "Por eso aquí el D3 acierta 83 %" era causal; queda descriptivo (el profesor pidió priorizar
  textos descriptivos en el curso de visualización).
- La fila "regla fija" no se explicaba: media línea.
- v5 y v6 cambiaron prompts y código, no solo prompts.
- Gráfico de pérdida rehecho con los criterios del curso de visualización del mismo profesor
  (`2026-1/Visualización de Datos`): dos líneas, nombres sobre las líneas, épocas rotuladas,
  letra y tipografía del documento, leyenda de figura descriptiva.
- Revisado sin cambios: los cuatro elementos obligatorios del PDF, cada cifra (ya recalculadas),
  el caso de falla contra su traza, el grafo contra el código.

### Redacción, pasada final (29 nov, noche)

Escaneo automático de marcas (rayas, punto y coma, dos puntos, "A, no B", "sino", "en vez de",
"así que", cierres) más un revisor nuevo a ciegas sobre el `.tex` y la sección D4 del README.
Corregido: antítesis "salen del generador, no de un modelo"; tres "así que" (uno era un cierre
interpretativo); "Lo que hay que enseñar es una conducta" (oración hendida); "tiene un tope
práctico" (anuncio abstracto); proporción y acierto mezclados en una cláusula; dos oraciones que
repetían lo mismo en "Tarea"; "obedece"; "nacen" repetido; en el README "el error que quedaba",
"Falla." / "Acierta." y el lector que "ve solo el mensaje" (no coincidía con el PDF). No se siguió
la propuesta de volver a "por eso el D3 acierta 83 %" (causal). Queda solo la cita textual del
Verificador ("calculo 2, no calculo 3"), que no se corrige. Una página en tectonic.

### Corrección simulada del profesor sobre la versión final (29 nov, noche)

Revisor nuevo como el profesor: 52/60 (~6,0 lineal; los revisores simulados del D2 y D3 daban
49-53 y el profesor puso 7). Cifras recalculadas por él, todas correctas. Hallazgos verificados y
corregidos en el `.tex` y el README: el D1 diagnosticó cuatro mecanismos (E3 y E4 los eliminó el
D2) y E2 se define como en el D1 ("depender de que la pregunta le apunte al dato"); "etiquetas
afirmativas", no "respuestas"; "con prompts el error baja, pero no desaparece" con la cifra del
control (212 a 227); separación con el umbral 0,85 y las plantillas quitadas; discrepancia entre
revisores (0/30 contra 7/30); unidad del eje (nats por token); encabezados "este sem." y
"próximo" explicados. Encabezado del PDF reordenado en tres líneas con los links en el mismo
formato; el del adaptador apunta a la revisión fija. No se hicieron: mensajes reales (experimento
posterior al sello, sin tiempo), reentrenar (rompe el protocolo).

### Segunda corrección simulada del profesor (29 nov, noche)

Revisor nuevo: 52,5/60 (~6,1). Cifras recalculadas, todas correctas. Hallazgos verificados con
código y corregidos en el `.tex` y el README:
- Caso de falla: "el adaptador no aprendió a mantener la lectura" era falso. Ante un primer
  rechazo el D4 mantuvo su lectura en 22 de 24 casos (D3 11 de 26). Los 30 rechazos de
  entrenamiento que había que mantener están escritos con duda ("podría…", 30 de 30) y los 30
  que había que obedecer citan la pregunta (0 con duda). En 18 y 129 el Verificador escribió un
  motivo concreto y equivocado y el adaptador lo obedeció.
- Piloto: de los 8 errores del D3, 4 son del Intérprete (3 de período: casos 2, 4, 10; 1 de
  mención: 27), 1 del Verificador (22, rechazo de "en marzo" bien leído) y 3 de la búsqueda o
  el Resolvedor (15, 19, 39). Antes decía 4 de período "como este segundo semestre".
- "Discreparon" era falso (error de Claude en la ronda anterior): cada revisor vio 30 pares
  distintos (0 ids en común).
- La desviación de la regla de revisión se dice como desviación.
- "media móvil geométrica"; "salidas ilegibles" en vez de "basura"; "supera" en vez de
  "mejora"; 91 % y 83 % con sus n; el D3 y el control "terminan en la misma respuesta" (el
  control tuvo 1 rechazo, no 2); la clasificación 14/8/11/1 se cita como manual en PLAN_D4.md;
  "E2 sigue abierto" pasa a "Identificación del ramo (E2)".
- README: `--piloto` aclarado (adaptador de plantillas del 13 nov).
No se hizo: acierto reponderado (análisis nuevo posterior a la prueba), etiquetas del grafo más
grandes (sin espacio), experimentos con GPU. Para caber se sacó "No hubo respuestas ilegibles
ni casos sin ramo" (sigue en el README) y se juntó el recorrido del rechazo en una oración.
