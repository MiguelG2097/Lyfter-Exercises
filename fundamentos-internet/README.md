# Fundamentos de Internet

## 1. Del Cliente al Servidor

Escribir `www.youtube.com` abre la página de inicio. Para ver un video específico, todavía tengo que seleccionarlo. Esto es lo que ocurre si entro por primera vez:

1. **El navegador interpreta la dirección.** Al presionar Enter, el navegador actúa como cliente. En `https://www.youtube.com/`, reconoce el protocolo seguro `https`, el nombre del servidor `www.youtube.com` y la ruta inicial `/`.
2. **El DNS busca la dirección IP.** Mi computadora consulta el sistema de nombres de dominio (DNS) para averiguar qué dirección corresponde a `www.youtube.com`. Puede recibir una o varias IP. El DNS resuelve el nombre.
3. **La IP permite llegar al destino.** El navegador utiliza una de esas direcciones para conectarse. Los datos viajan en paquetes desde mi computadora, pasan por el router de mi red y por la red de mi proveedor de Internet. Otros routers reenvían los paquetes hacia la IP de destino.
4. **El navegador establece una conexión segura.** Con HTTPS, el navegador comprueba el certificado del sitio y establece una comunicación cifrada mediante TLS. HTTP define cómo se intercambian las solicitudes y respuestas; el cifrado protege la información durante el trayecto.
5. **El cliente solicita la página y el servidor responde.** El navegador envía una solicitud HTTP `GET /`. Si el servidor la procesa correctamente, puede devolver `200 OK` con el HTML. El navegador interpreta ese documento y solicita otros recursos, como hojas de estilo, código JavaScript e imágenes. Así aparecen los títulos y las miniaturas.
6. **Selecciono un video.** Al hacer clic en la miniatura, el reproductor solicita los datos del video elegido y empieza a descargar segmentos de audio y video. Estos pueden venir de otros servidores que distribuyen el contenido.
7. **Empieza la reproducción.** El reproductor guarda temporalmente los primeros segmentos en una memoria llamada *búfer*. Cuando tiene datos suficientes, el navegador decodifica el video, muestra las imágenes y reproduce el audio mientras sigue descargando los siguientes segmentos.


## 2. Frontend y Backend en acción

En una aplicación para agendar citas médicas, el paciente puede ver un horario libre y, unos segundos después, encontrarlo ocupado. La diferencia entre **mostrar un horario** y **confirmar una reserva** explica cómo se divide el trabajo.

| Parte | Responsabilidades | Tres tecnologías que usaría |
|---|---|---|
| Frontend | Muestra el calendario y los médicos disponibles. Recoge la selección del paciente y muestra la confirmación o el aviso de que el horario ya se ocupó. | HTML para la estructura, CSS para el diseño y JavaScript para las interacciones y las solicitudes. |
| Backend | Identifica al paciente, consulta los horarios, comprueba la disponibilidad al reservar y registra la cita sin permitir que dos personas ocupen el mismo turno. | Python para la lógica, FastAPI para exponer la API y PostgreSQL para almacenar los datos. |

**¿Cómo se comunican?** En este ejemplo, el frontend envía solicitudes HTTP (*requests*) por HTTPS a la API del backend. El servidor devuelve respuestas (*responses*) con un código de estado y, cuando corresponde, datos en JSON.

1. **Consultar.** Al elegir un médico y una fecha, el frontend envía `GET /medicos/7/horarios?fecha=2027-02-10`. El `7` identifica al médico en la ruta y `fecha` filtra los resultados. El backend responde con `200 OK` y los horarios disponibles.
2. **Reservar.** El paciente selecciona las 9:00 a. m. y presiona **Confirmar cita**. El frontend envía `POST /citas` con el identificador del horario elegido. El backend identifica al paciente por su sesión y comprueba de nuevo que el turno esté libre antes de guardarlo.
3. **Mostrar el resultado.** Si se registra la cita, la API responde con `201 Created` y su identificador. Si otra persona ya reservó ese turno, devuelve `409 Conflict`. En ese caso, el frontend actualiza los horarios y permite escoger otro.


## 3. REST vs SOAP vs GraphQL

| Tipo de API | Formato de datos usado | Nivel de flexibilidad | Dificultad de implementación | Uso actual (Alta / Media / Baja) |
|---|---|---|---|---|
| REST | JSON, XML u otros | Media: el servidor define la respuesta de cada ruta y puede ofrecer filtros. | Baja para operaciones básicas con HTTP. | Alta |
| SOAP | XML | Baja: los mensajes siguen una estructura estricta y operaciones definidas por el servicio. | Alta por la estructura de los mensajes y los contratos de servicio. | Baja |
| GraphQL | Consultas GraphQL y respuestas normalmente en JSON | Alta: el cliente elige los campos dentro del esquema permitido. | Media: hay que definir los tipos y cómo obtener cada dato. | Media |


**¿Cuál es más apropiada para una startup moderna? ¿Por qué?**

Para la primera versión de un sistema de reservas en línea elegiría **REST**. Las acciones principales se pueden representar con pocos métodos y rutas: consultar disponibilidad con `GET /horarios`, crear una reserva con `POST /reservas` y cambiar su horario con `PATCH /reservas/128`. El equipo puede probar estas operaciones en Postman antes de terminar la interfaz.

## 4. Explorando APIs con Postman

### 4.1 Selección de la API

- **Nombre de la API:** [JSONPlaceholder](https://jsonplaceholder.typicode.com/).
- **Descripción:** Es una API REST pública y gratuita que ofrece datos de prueba, como publicaciones, comentarios y usuarios. Elegí el recurso `/posts` para consultar una publicación y simular la creación y la edición de avisos. No requiere cuenta, API key ni token.



### 4.2 Configuración en Postman

- **Nombre de la colección:** [JSONPlaceholder](postman/coleccion-jsonplaceholder.postman_collection.json).
- **Entorno:** [JSONPlaceholder - Práctica](postman/environment-jsonplaceholder.postman_environment.json).
- **Solicitudes agregadas:**
  - `GET` — Consultar la publicación 1.
  - `POST` — Crear un aviso sobre horarios disponibles.
  - `PATCH` — Modificar únicamente el título de la publicación 1.
  - `GET` — Volver a consultar la publicación 1 para verificar si conservó el cambio.

| Variable del entorno | Valor | Para qué sirve |
|---|---|---|
| `{{baseUrl}}` | `https://jsonplaceholder.typicode.com` | Direcciona las cuatro solicitudes al mismo servicio. |
| `{{postId}}` | `1` | Identifica la publicación que se consulta y se modifica. |

**Cómo reproducir la práctica:** en Postman, usar **Import** para cargar los dos archivos JSON de la carpeta `postman/`. Seleccionar el entorno **JSONPlaceholder - Práctica** y ejecutar las solicitudes del 1 al 4 con **Send** o desde **Run collection**. Cada solicitud incluye una respuesta guardada como ejemplo y tres pruebas automáticas.

### 4.3 Ejecución y análisis

La colección se ejecutó con Newman, la herramienta de línea de comandos de Postman. Las cuatro solicitudes recibieron respuesta y pasaron las **12 comprobaciones** de estado HTTP, formato y contenido. La tabla muestra los resultados de esa ejecución.

| Solicitud | Método | Endpoint | Código de estado | Notas |
|---|---|---|---|---|
| Consultar publicación | `GET` | `/posts/1` | `200 OK` | El cuerpo contiene el ID 1, el título original, el texto y el ID del autor. |
| Crear publicación | `POST` | `/posts` | `201 Created` | La API devolvió los datos enviados y asignó el ID 101. |
| Actualizar título | `PATCH` | `/posts/1` | `200 OK` | La respuesta muestra el nuevo título y conserva el texto original. |
| Comprobar persistencia | `GET` | `/posts/1` | `200 OK` | Volvió el título inicial. El cambio del PATCH no quedó guardado. |

**Encabezados.** En las cuatro solicitudes se envió `Accept: application/json` para pedir una respuesta JSON. En `POST` y `PATCH` también se envió `Content-Type: application/json` para indicar el formato del cuerpo. No se necesitó `Authorization`. Las cuatro respuestas incluyeron `Content-Type: application/json; charset=utf-8`. El `POST` también devolvió `Location: https://jsonplaceholder.typicode.com/posts/101`, que indica la dirección del recurso cuya creación se simuló.

### 4.4 Explicación técnica

Las siguientes rutas se combinan con la URL base del entorno. Los ejemplos muestran los campos relevantes de las respuestas. Los cuerpos completos están guardados en la colección.

#### 1. Consultar publicación

- **Método HTTP:** `GET`
- **Endpoint:** `{{baseUrl}}/posts/{{postId}}`
- **Parámetros / body:** El parámetro de ruta `postId` vale `1`. No se envía cuerpo.

**Descripción de la respuesta:** El servidor devuelve la publicación solicitada. El script de Postman guarda el título como referencia para la última consulta.

```json
{
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
}
```

#### 2. Crear publicación

- **Método HTTP:** `POST`
- **Endpoint:** `{{baseUrl}}/posts`
- **Parámetros / body:** No hay parámetros de ruta ni de consulta. El cuerpo contiene el título, el texto y el identificador del autor:

```json
{
  "title": "Agenda de citas",
  "body": "Nuevos horarios disponibles para reservar citas.",
  "userId": 1
}
```

**Descripción de la respuesta:** La API devuelve los tres campos enviados y agrega `id: 101`. El campo `userId` identifica al autor; `id` identifica la publicación.

```json
{
  "title": "Agenda de citas",
  "body": "Nuevos horarios disponibles para reservar citas.",
  "userId": 1,
  "id": 101
}
```

#### 3. Actualizar título

- **Método HTTP:** `PATCH`
- **Endpoint:** `{{baseUrl}}/posts/{{postId}}`
- **Parámetros / body:** El parámetro de ruta `postId` vale `1`. Solo se envía el campo que se desea modificar:

```json
{
  "title": "Agenda de citas actualizada"
}
```

**Descripción de la respuesta:** La API devuelve el título nuevo junto con los demás datos de la publicación original. Uso la publicación 1 porque ya existe en los datos de prueba. El ID 101 del paso anterior corresponde a una creación simulada.

```json
{
  "id": 1,
  "title": "Agenda de citas actualizada"
}
```

#### 4. Comprobar persistencia

- **Método HTTP:** `GET`
- **Endpoint:** `{{baseUrl}}/posts/{{postId}}`
- **Parámetros / body:** Se vuelve a usar `postId = 1`, sin cuerpo ni parámetros de consulta.

**Descripción de la respuesta:** El título coincide con el de la primera consulta y es distinto del que devolvió el PATCH. Esto confirma que la actualización fue temporal.

```json
{
  "id": 1,
  "title": "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
}
```

**¿Qué aprendiste del proceso?**

Aprendí que el método cambia lo que le pido al servidor, aunque la ruta sea la misma. Con `GET /posts/1` consulté la publicación y con `PATCH /posts/1` envié solo el título que quería cambiar. También entendí la diferencia entre el *body* de HTTP, que contiene todo el JSON, y el campo `body` de esta API, que solo contiene el texto de una publicación.

### 4.5 Reflexión final

Lo que más me llamó la atención fue que el servidor respondió con `200 OK` y el título actualizado, pero al consultar la publicación de nuevo apareció el título original. Aprendí que, para interpretar una respuesta, tengo que conocer qué ofrece la API. En este caso, la documentación aclara que los cambios se simulan. En una aplicación de citas, en cambio, esperaría poder consultar la reserva después de recibir la confirmación.

Postman me ayudó a separar lo que envía el cliente de lo que devuelve el servidor. Al comparar los ejemplos de la colección pude ver que el identificador de la publicación venía en la respuesta del `POST`, aunque no lo había enviado. Si una cita no apareciera en el calendario, ahora probaría primero la consulta desde Postman para saber si la API devuelve la cita o si el problema está en cómo la interfaz muestra los datos.

---
