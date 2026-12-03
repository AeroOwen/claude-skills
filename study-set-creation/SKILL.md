---
name: "study-set-creation"
description: "Usar cuando Max sube PDFs de teoría de una asignatura y quiere entenderla: construye un artifact HTML interactivo centrado en su comprensión del tema."
---

# Teoría interactiva a partir de PDFs

Objetivo único: maximizar la comprensión de Max del tema para que saque la máxima nota en el examen. No es un resumen. TODAS las decisiones (qué incluir, en qué orden, qué figura, qué laboratorio, qué pregunta, qué estética) se toman con ese único criterio: «¿esto le ayuda a entenderlo mejor, a que se le quede y a rendir más en el examen?». Si algo no suma a eso, no va.

La página debe poder ser su ÚNICA fuente de estudio de la materia: alguien que no ha ido a clase tiene que entenderlo todo solo con ella. Los apuntes suelen dar resultados sin explicar; la página pone la explicación que falta. Ante la duda, explica más, no menos.

## Proceso
1. Lee los PDFs enteros antes de escribir nada, incluidas fórmulas, figuras y pies de figura. Si hay apuntes de clase, guiones o ejercicios resueltos, intégralos donde correspondan.
1b. Pasada de figuras OBLIGATORIA, antes de escribir (sigue el paso 5 de pdf-to-markdown): mira TODAS las páginas de TODOS los PDF en hojas de contactos, sin excepción, aunque el texto parezca completo. Las diapositivas y los esquemas casi nunca se traducen bien a markdown: símbolos, barras de negación, ejemplos resueltos, diagramas de estados, cronogramas, tablas dibujadas y fórmulas escritas dentro de figuras solo existen en la imagen. Clasifica cada figura (alta, media, baja) y apunta qué contenido aporta que el texto no tiene, para incorporarlo a la página. No empieces a escribir hasta haber terminado esta pasada.
2. Haz un esquema de los conceptos y de cómo depende cada uno de los anteriores. Ordena la página en ese orden lógico, que puede no ser el de las diapositivas.
3. Escribe la página, publícala como artifact, revísala renderizada (captura con Playwright) y corrige lo que no se lea bien o no sea correcto.
4. Si ya existe un artifact de la asignatura, pregunta si añadir el tema a ese artifact (como secciones nuevas) o crear uno nuevo.

## Contenido
- Sigue la notación y los símbolos de los apuntes. Si un símbolo se usa con dos significados, avísalo en la página.
- No inventes contenido que no esté en los apuntes. Si añades algo para que se entienda (un paso intermedio, una intuición física), márcalo como aclaración.
- Cada concepto se explica desde cero, en este orden: qué es (con una intuición o analogía cotidiana si ayuda), por qué hace falta (qué problema resuelve) y cómo funciona o de dónde sale su ecuación. Nunca una fórmula, tabla o lista sin el porqué al lado. Si los apuntes solo enuncian algo, añade la explicación como aclaración.
- Cada concepto lleva al menos un ejemplo resuelto paso a paso (primero los de los apuntes y diapositivas), en el que cada paso diga qué se hace y por qué.
- Transiciones: cada idea se apoya en la anterior y dice cómo conecta (por ejemplo, «un contador es un caso particular de máquina de estados»).
- Derivaciones completas: parte de las ecuaciones generales (conservación, equilibrio, definiciones) y llega al resultado paso a paso, sin saltos. En cada paso, una línea que diga POR QUÉ se hace (qué condición se impone y por qué eso da esa forma). Si un paso usa una identidad o una integral conocida, escríbela.
- Define cada símbolo en línea la primera vez que aparece, nunca en un glosario aparte.
- Mantén todo simbólico; los números solo al final, en ejemplos.
- Si detectas un error o una errata en los apuntes (un signo, un factor, un subíndice), NO lo señales dentro del artifact: escribe directamente la versión correcta, sin recuadros de errata ni menciones al error. Las erratas encontradas se cuentan solo en el mensaje de entrega.
- Al final de cada sección: un recuadro «Fórmulas clave» con las fórmulas de esa sección, cada una con una línea de qué calcula y cuándo se usa.

## Figuras de los PDF
- Incrusta en la página todas las figuras de importancia alta siempre que sea posible, y las de media cuando ayuden, al lado del concepto que ilustran (no en un anexo). Cada una con un pie que diga qué mirar y por qué importa, en una o dos líneas.
- Para no saturar: en el texto, como mucho una o dos figuras clave por idea, a ancho de columna (nunca rejillas de miniaturas en el cuerpo). El resto de figuras del apartado van en un desplegable «Más diapositivas de este apartado (n)» al final del apartado.
- Si una figura contiene contenido que el texto no tiene (un ejemplo resuelto, una fórmula, un dato), además de incrustarla, escribe ese contenido en el texto con su explicación.
- Diapositivas: recorta la diapositiva entera (sin la banda de título). Apuntes: recorta la figura por su caja. Manuscritos o soluciones escaneadas: página entera en gris, en un desplegable para intentar el problema antes de ver la solución.
- Con muchas figuras, publica el artifact como varios archivos (index.html más img/*.jpg con carga diferida) y añade ampliación al hacer clic.
- Al final de la página, un inventario de todas las figuras de los PDF con su importancia y si están incrustadas.
- Antes de dar algo por errata y corregirlo, compruébalo en la imagen de la página: la conversión a texto pierde barras y signos.

## Interactividad (solo donde ayude a entender)
- Laboratorios pequeños donde mover un parámetro con un deslizador cambia una gráfica o un esquema calculado con las fórmulas reales del tema. Junto a cada uno, una frase que diga qué observar.
- Esquemas propios (SVG o canvas) con geometría real calculada, no dibujos aproximados: fuerzas, ejes, ángulos, sentidos positivos. Etiquetas con los mismos símbolos del texto, sin solaparse. Nunca generación de imagen.
- Preguntas de comprobación al final de cada sección (2 o 3), con la respuesta oculta y explicada. Que pregunten por el porqué, no por memorizar.
- Pasos de derivaciones largas plegables, para poder intentarlas antes de ver la solución.
- Sin interactividad decorativa: si un control no enseña nada, se quita.

## Estudio activo (active recall y repaso espaciado)
- «Antes de leer» al inicio de cada sección: 1 o 2 preguntas para responder sin mirar, con las respuestas plegadas. Una recupera lo de secciones anteriores que esta necesita (intercalado) y otra pide predecir lo que se va a leer.
- Botón «Modo recall» en la barra superior: tapa la columna de fórmulas de todos los recuadros «Fórmulas clave» (queda visible para qué sirve cada una) y se destapa tocando cada celda.
- Botón «Tarjetas»: repaso espaciado tipo Leitner generado automáticamente desde las fórmulas clave, las preguntas de comprobación y las de «Antes de leer». Botones «No lo sabía / Dudé / Lo sabía»; las falladas vuelven en la misma sesión y las sabidas se espacian (1, 2, 4, 8 y 16 días). Unas 15 nuevas como máximo por sesión. El botón muestra cuántas hay pendientes.
- El progreso (secciones repasadas, apartados resueltos, estado de las tarjetas) se guarda en localStorage con try/catch; en la entrega se avisa de que vive solo en ese navegador.

## Ejercicios tipo examen (al final de cada sección)
- Al final de cada sección o concepto, uno o dos ejercicios cortos cuyo protagonista sea justo ese concepto. Nada de preguntas genéricas ni de relleno: tienen que parecer apartados de examen de la asignatura.
- Modelo: los exámenes que Max haya subido (estilo de enunciado, tipo de datos, apartados a), b), c), tablas que se usan). Datos realistas (materiales, catálogos y tablas de los apuntes), con números que no salgan redondos por casualidad.
- Cada apartado con respuesta comprobable. Numéricos: casilla con unidad y tolerancia relativa (2 % por defecto; más si la magnitud es muy sensible, como vidas en ciclos). Conceptuales: desplegable de opciones. La comprobación acepta coma decimal y orienta sobre el error (signo, «cerca: revisa redondeos o un factor», porcentaje de desviación).
- Cada ejercicio con una «Pista» plegada y una «Solución paso a paso» plegada que siga el método de la página: ecuaciones generales, símbolos definidos en línea, todo simbólico y números al final, con una línea del porqué de cada paso.
- Al cerrar un bloque, un problema completo de examen que encadene todos sus conceptos.
- Si los exámenes subidos tienen solución, se resuelven en la página como ejemplos; los ejercicios nuevos son distintos y se marcan como de creación propia.

## Estética («vibe» del tema)
- La página debe ser muy atractiva visualmente, con una identidad propia sacada del tema, no una plantilla neutra. Antes de escribir el CSS, decide la «vibe» en una frase (ejemplos: electrónica digital, placa PCB y osciloscopio; fluidos, flujo y líneas de corriente; estructuras, plano técnico y cotas; termodinámica, diagramas T-s y tonos de calor).
- Aplícala de forma coherente en todo: paleta, tipografías (una de títulos con carácter, una de texto legible y una monoespaciada para datos y código, desde Google Fonts), fondo con un motivo sutil del tema, cabecera ilustrada en SVG propio, etiquetas de sección temáticas (por ejemplo, un chip con el nombre del bloque), indicadores de «repasada» acordes al tema y laboratorios con aspecto de instrumento.
- Tema oscuro y claro, los dos cuidados; el oscuro puede ser el que más exprese la vibe y ser el de inicio.
- La estética nunca resta legibilidad: contraste suficiente, fórmulas y figuras sobre fondo que se lean, motivos de fondo muy tenues y nada animado que distraiga.
- Revisa la captura renderizada en los dos temas antes de entregar.

## Estructura y claridad visual
- Arriba del todo, una guía breve «Cómo usar esta página» con la leyenda de los tipos de recuadro y el orden de estudio: recordar antes de leer, intentar las derivaciones, ejercicios sin mirar la solución, modo recall y tarjetas al día siguiente.
- Cada sección empieza con un recuadro «Mapa»: qué se va a aprender, por qué importa y de qué fuentes sale, en dos o tres líneas.
- Subapartados numerados (1.1, 1.2...), una sola idea por subapartado.
- Procedimientos como pasos numerados; comparaciones (tipos, ventajas e inconvenientes) como tablas.
- Pocos tipos de recuadro, distintos y reconocibles por color: antes de leer, ejemplo, aclaración, laboratorio, fórmulas clave, comprobación, ejercicio tipo examen.
- Ancho de línea limitado (unos 72 caracteres) y aire entre bloques. Si una zona se ve cargada, se divide o se pliega.

## Formato
- Fórmulas en LaTeX renderizado (MathJax desde cdnjs), sin desbordarse en móvil (envolver las ecuaciones largas en un contenedor con scroll horizontal).
- Barra lateral con el índice, botón para mostrarla y ocultarla, y marcas de «sección repasada».
- Frases cortas y concretas, sin relleno. Un razonamiento por línea.
- Sin guiones largos ni medios en el texto (usar comas, dos puntos o paréntesis).
- Tema claro y oscuro.
- En el idioma de los apuntes (normalmente español).

## Antes de entregar
- Comprueba numéricamente los resultados que se puedan comprobar (que una integral dé lo que dicen los apuntes, que un laboratorio reproduzca los valores de una figura).
- Revisa que no falte ningún concepto ni fórmula de los PDFs, incluidos los que solo aparecen en figuras (código, ejemplos, diagramas).
- Comprueba en la captura renderizada que todas las imágenes cargan y se leen.
- Calcula en Python la respuesta de cada apartado de los ejercicios antes de escribirlos. Después, en el navegador (Playwright), rellena todas las respuestas correctas para confirmar que se aceptan, y una incorrecta para confirmar que se rechaza.
- Relée cada sección como si no hubieras ido a clase: si algún paso, fórmula o término no se entiende solo con lo escrito, añade la explicación antes de entregar.
- Al entregar, di en dos líneas qué secciones hay, cuántas figuras se han revisado e incrustado, qué erratas se han encontrado y qué no se ha podido cubrir.