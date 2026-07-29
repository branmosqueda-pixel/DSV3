# Tratado técnico V3 — Análisis de supervivencia y modelos Cox

## Mecanismo profundo

Los datos censurados contienen información parcial: sabemos que el evento no ocurrió hasta cierto tiempo. Kaplan–Meier estima supervivencia sin covariables, log-rank compara curvas bajo supuestos y Cox modela hazard relativo. Riesgo acumulado a un horizonte se obtiene de 1-S(t), no del hazard instantáneo.

## Supuestos y estructura del problema

### Duración

Tiempo desde un origen definido hasta evento o cierre. Orígenes inconsistentes hacen incomparables las filas.

**Supuesto operativo.** La información que alimenta Duración debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa curvas y at-risk table. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Censura derecha

Se conoce que T excede el tiempo observado, no el tiempo exacto. Debe ser no informativa condicionalmente para estimadores estándar.

**Supuesto operativo.** La información que alimenta Censura derecha debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa censura por grupo. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Función de supervivencia

S(t)=P(T>t), probabilidad de permanecer sin evento más allá de t.

**Supuesto operativo.** La información que alimenta Función de supervivencia debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa Schoenfeld. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Hazard

Tasa instantánea condicional a haber sobrevivido hasta t. No es una probabilidad acumulada y puede superar 1 en unidades de tasa.

**Supuesto operativo.** La información que alimenta Hazard debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa concordance. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Kaplan–Meier

Producto de probabilidades condicionales en tiempos de evento, incorporando censura en el conjunto en riesgo.

**Supuesto operativo.** La información que alimenta Kaplan–Meier debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa residuales martingala. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Log-rank

Compara curvas ponderando diferencias entre eventos observados y esperados. Tiene mayor sensibilidad bajo riesgos proporcionales.

**Supuesto operativo.** La información que alimenta Log-rank debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa calibración temporal. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Cox PH

Modela hazard como baseline no paramétrico multiplicado por exp(Xβ). El hazard ratio es multiplicativo y constante en tiempo bajo PH.

**Supuesto operativo.** La información que alimenta Cox PH debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa curvas y at-risk table. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Proporcionalidad

Se evalúa con residuos de Schoenfeld, gráficos e interacciones con tiempo. Una violación puede requerir estratificación o coeficientes temporales.

**Supuesto operativo.** La información que alimenta Proporcionalidad debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa censura por grupo. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Predicción temporal

El Cox produce supervivencia individual combinando baseline y riesgo relativo; se reportan probabilidades a horizontes útiles.

**Supuesto operativo.** La información que alimenta Predicción temporal debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa Schoenfeld. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Kaplan–Meier.

$$
\hat S(t)=\prod_{t_i\le t}\left(1-\frac{d_i}{n_i}\right)
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Modelo Cox.

$$
h(t\mid x)=h_0(t)\exp(x^T\beta)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Hazard ratio por unidad de covariable.

$$
HR_j=\exp(\beta_j)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Supervivencia individual bajo Cox.

$$
S(t\mid x)=S_0(t)^{\exp(x^T\beta)}
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Considera cinco clientes con tiempos 2, 3, 3, 5 y 6 meses; en 2 y 3 ocurre churn, uno de los tiempos 3 está censurado. Kaplan–Meier multiplica probabilidades condicionales solo en tiempos de evento. Si antes del mes 2 hay cinco en riesgo y ocurre un evento, el factor es $4/5$. En el mes 3 quedan cuatro en riesgo y ocurre un evento, el factor es $3/4$; la supervivencia pasa a $(4/5)(3/4)=0.60$. El censurado reduce el conjunto en riesgo después de su tiempo, pero no se cuenta como evento.

## Alternativas y trade-offs

- **time-varying covariates:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **competing risks:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **AFT:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **left truncation:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **recurrent events:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### curvas y at-risk table
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### censura por grupo
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### Schoenfeld
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### concordance
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### residuales martingala
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### calibración temporal
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## Por qué la censura cambia la estadística

En clasificación de churn, una persona activa al cierre suele etiquetarse como 0. En supervivencia, esa persona aporta información: sabemos que su tiempo de evento excede su tenure observado. Si la descartas pierdes datos; si la tratas como “nunca abandonará” introduces sesgo. La contribución a la verosimilitud depende de si ocurrió evento:

$$
L_i=f(t_i\mid x_i)^{\delta_i}S(t_i\mid x_i)^{1-\delta_i},
$$

donde $\delta_i=1$ indica evento y 0 censura. Un evento aporta densidad en $t_i$; una censura aporta probabilidad de sobrevivir al menos hasta $t_i$.

La censura no informativa significa que, condicionalmente a variables del modelo, el mecanismo de censura no aporta información adicional sobre el tiempo latente. Si clientes de alto riesgo desaparecen del sistema y se censuran por pérdida de seguimiento, KM puede ser optimista.

## Kaplan–Meier paso a paso

Ordena tiempos de evento distintos. Justo antes de cada tiempo $t_i$, hay $n_i$ unidades en riesgo y ocurren $d_i$ eventos. La probabilidad condicional estimada de sobrevivir ese instante es $(n_i-d_i)/n_i$. Multiplicar probabilidades produce la curva. Las censuras reducen el conjunto en riesgo después de su tiempo, pero no causan un salto vertical.

Ejemplo: 10 clientes inician; en mes 2 ocurren 2 eventos, por lo que el factor es 8/10. Antes del mes 4 quedan 7 en riesgo por una censura y ocurre 1 evento: factor 6/7. Entonces $S(4)=(8/10)(6/7)=0.686$. La mediana es el primer tiempo donde $S(t)\le0.5$; si la curva nunca baja a 0.5, no debe inventarse una mediana.

Los intervalos se construyen comúnmente con varianza de Greenwood y transformaciones para permanecer en [0,1]. Reporta tabla de números en riesgo: curvas con pocos sobrevivientes al final son muy inciertas.

## Log-rank

En cada tiempo de evento, el test compara eventos observados en un grupo con los esperados bajo igualdad de hazards. Suma diferencias con varianza apropiada y forma un estadístico aproximadamente chi-cuadrado. El test pondera eventos de manera que funciona bien cuando la razón de hazards es aproximadamente constante. Curvas que se cruzan pueden producir un p-valor poco representativo; considera pruebas ponderadas o modelos con efecto temporal.

## Cox y verosimilitud parcial

Cox evita especificar $h_0(t)$. En un tiempo donde falla la unidad $i$, la probabilidad condicional de que sea esa unidad, dado que alguien del conjunto en riesgo falla, es

$$
\frac{\exp(x_i^T\beta)}{\sum_{j\in R(t_i)}\exp(x_j^T\beta)}.
$$

El producto de estos términos forma la verosimilitud parcial. Maximizarla estima $\beta$ sin estimar inicialmente el baseline. Con empates de tiempo se usan aproximaciones como Efron o Breslow.

Un HR de 1.30 para tickets significa 30% mayor hazard por unidad adicional, manteniendo variables del modelo. No significa 30% menor tiempo medio ni 30 puntos porcentuales más de churn. Para comunicar riesgo absoluto, calcula $S(t\mid x)$ en horizontes concretos.

## Proporcionalidad y forma funcional

PH implica que la razón de hazards de dos perfiles no cambia con t. Los residuos de Schoenfeld no deberían mostrar tendencia temporal. `check_assumptions` combina tests y gráficos; con muestras grandes detectará desviaciones pequeñas, por lo que importa la magnitud. Soluciones: estratificar una variable, añadir interacción con tiempo, dividir periodos o usar AFT.

Para covariables continuas, linealidad en log-hazard también es supuesto. Residuos martingala, splines y comparación de especificaciones ayudan. Variables dependientes del tiempo requieren formato start-stop y modelos time-varying; usar el valor final como si existiera desde el inicio causa leakage.

## Evaluación

Concordance mide orden de riesgo entre pares comparables, pero no calibración. Evalúa Brier dependiente del tiempo, curvas de calibración a 3/6/12 meses y desempeño por cohortes. La política de intervención debe combinar riesgo absoluto, valor y ventana accionable; un HR alto con supervivencia aún alta puede no justificar contacto inmediato.

