## Entregable README - Ficha 3147247

**Apellido y dominio asignado:**  
- Muñoz Contreras  
- Dominio: Lavandería

**Resumen de tests implementados:**  
- Tests de creación, consulta, actualización y eliminación de pedidos de lavandería.
- Validaciones de peso máximo, tipo de servicio, y fecha de entrega.
- Tests de calidad y casos críticos específicos del negocio.
- Suite con más de 10 tests únicos y personalizados.

**Instrucciones para ejecutar la suite:**  
1. Instala dependencias:

### ❓ **Preguntas que debes poder responder:**

- ¿Por qué elegiste esos casos de prueba para tu negocio específico?
  - Porque en lavandería es fundamental validar la creación, actualización y eliminación de pedidos, así como los límites de peso, tipos de servicio y fechas de entrega. Estos casos reflejan los procesos reales y riesgos del negocio.

- ¿Qué validaciones son críticas en tu dominio?
  - Validación de peso máximo permitido por pedido.
  - Validación de tipo de servicio (solo servicios reales de lavandería).
  - Validación de fecha de entrega (no se aceptan fechas pasadas).
  - Validación de estado y cancelación de pedidos.

- ¿Cómo manejas los casos de error únicos de tu negocio?
  - Mediante tests que verifican respuestas de error específicas (por ejemplo, exceso de peso, tipo de servicio inválido, fecha inválida), asegurando que la API devuelva el código y mensaje correcto para cada situación.

- ¿Qué cobertura es más importante para tu tipo de aplicación?
  - Cobertura en las funciones de gestión de pedidos (CRUD), validaciones de negocio y manejo de errores. Es clave que todas las rutas y reglas críticas estén cubiertas para garantizar la calidad y seguridad del sistema de lavandería.


### Preguntas de verificación para Lavandería (Muñoz Contreras) - RESPUESTAS

1. ¿Cómo validas el peso máximo y el tipo de servicio en cada pedido de lavandería?
   - Implemento tests que verifican que no se permita crear pedidos con peso superior al límite y que solo se acepten servicios reales de lavandería (lavado, planchado, secado, desmanchado). Si el tipo de servicio es inválido o el peso excede el máximo, la API responde con error.

2. ¿Qué pruebas tienes para asegurar que la fecha de entrega y el estado del pedido sean correctos?
   - Realizo tests que validan que la fecha de entrega no sea anterior a la fecha actual y que el estado del pedido se pueda actualizar correctamente (por ejemplo, de 'pendiente' a 'entregado' o 'cancelado'). También verifico que la cancelación de pedidos funcione y que los estados se reflejen en la consulta.

3. ¿Qué casos de error y situaciones límite consideras en tus tests (por ejemplo, servicios no disponibles o datos faltantes)?
   - Incluyo pruebas para servicios no disponibles, pedidos sin cliente, datos faltantes y formatos incorrectos. Así garantizo que la API maneje correctamente los errores y devuelva mensajes claros y códigos de estado apropiados.

PS C:\Users\Aprendiz\Downloads\ficha-3147247\ficha-3147247> pytest tests_lavanderia/ -v
============================== test session starts ===============================
platform win32 -- Python 3.12.1, pytest-8.4.2, pluggy-1.6.0 -- C:\Users\Aprendiz\AppData\Local\Programs\Python\Python312\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\Aprendiz\Downloads\ficha-3147247\ficha-3147247
plugins: anyio-4.6.2.post1, Flask-Dance-7.1.0, asyncio-1.1.0, mock-3.15.0
asyncio: mode=Mode.STRICT, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 10 items                                                                

tests_lavanderia/test_lavanderia_basic.py::TestLaundryBasic::test_laundry_crear_pedido_servicio_invalido PASSED [ 10%]
tests_lavanderia/test_lavanderia_basic.py::TestLaundryBasic::test_laundry_obtener_pedidos_cliente PASSED [ 20%]
tests_lavanderia/test_lavanderia_basic.py::TestLaundryBasic::test_laundry_consultar_estado_pedido PASSED [ 30%]
tests_lavanderia/test_lavanderia_basic.py::TestLaundryBasic::test_laundry_cancelar_pedido PASSED [ 40%]
tests_lavanderia/test_lavanderia_calidad.py::TestLaundryCalidad::test_laundry_validar_fecha_entrega PASSED [ 50%]
tests_lavanderia/test_lavanderia_criticas.py::TestLaundryFuncionesCriticas::test_laundry_pedido_exceso_peso PASSED [ 60%]
tests_lavanderia/test_lavanderia_endpoints.py::TestLaundryEndpoints::test_laundry_crear_pedido PASSED [ 70%]
tests_lavanderia/test_lavanderia_endpoints.py::TestLaundryEndpoints::test_laundry_actualizar_estado_pedido PASSED [ 80%]
tests_lavanderia/test_lavanderia_endpoints.py::TestLaundryEndpoints::test_laundry_eliminar_pedido PASSED [ 90%]
tests_lavanderia/test_lavanderia_endpoints.py::TestLaundryEndpoints::test_laundry_obtener_pedidos_cliente PASSED [100%]

=============================== 10 passed in 0.31s =============================== 
PS C:\Users\Aprendiz\Downloads\ficha-3147247\ficha-3147247>