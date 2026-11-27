Son dos formas de entrenar modelos de Machine Learning, que se diferencian principalmente en cómo y cuándo reciben los datos para aprender.

### 1. Batch Learning (Aprendizaje por lotes)

Consiste en entrenar un modelo utilizando un conjunto completo de datos de una sola vez o en grandes lotes.

- El modelo aprende con los datos disponibles.
    
- Una vez entrenado, se utiliza para realizar predicciones.
    
- Para incorporar nuevos datos, generalmente necesita volver a entrenarse.
    
- Requiere más recursos durante el entrenamiento.
    

Ejemplo: una empresa entrena un modelo con todos los datos de ventas de un año para predecir las ventas futuras.

### 2. Online Learning (Aprendizaje en línea)

Consiste en entrenar un modelo de manera continua, incorporando datos nuevos progresivamente.

- Aprende a medida que recibe nuevos datos.
    
- Actualiza sus conocimientos sin tener que entrenarse desde cero.
    
- Se adapta rápidamente a los cambios.
    
- Puede funcionar con recursos más limitados.
    

Ejemplo: una plataforma de recomendaciones aprende continuamente de los productos que compra o consulta cada usuario para mejorar sus recomendaciones.

### Comparación

|Característica|Batch Learning|Online Learning|
|---|---|---|
|Entrenamiento|Por lotes de datos.|Continuo y progresivo.|
|Nuevos datos|Requiere volver a entrenar.|Se incorporan continuamente.|
|Actualización|Menos frecuente.|Más frecuente.|
|Recursos|Puede requerir más recursos.|Puede funcionar con menos recursos.|
|Adaptación|Más lenta ante cambios.|Más rápida ante cambios.|

En conclusión:

- Batch Learning: aprende con grandes cantidades de datos y se actualiza mediante nuevos entrenamientos.
    
- Online Learning: aprende progresivamente a medida que recibe nuevos datos, adaptándose continuamente a los cambios.