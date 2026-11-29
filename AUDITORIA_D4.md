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

(se llena durante la auditoría)
