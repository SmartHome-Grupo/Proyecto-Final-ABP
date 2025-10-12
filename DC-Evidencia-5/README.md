<img width="938" height="902" alt="Image" src="https://github.com/user-attachments/assets/fa54a3f7-bd1f-4750-9d1b-44fc747911ca" />

## Justificación del diagrama de clases

El diagrama de clases adjunto representa la estructura del sistema bajo un enfoque de Programación Orientada a Objetos, mostrando las clases que lo componen junto con sus atributos y métodos, así también como las relaciones que existen entre ellas.

## Visibilidad de atributos

En cuanto a la visibilidad de los atributos, se definieron como *privados* aquellos que requieren un acceso restringido desde fuera de la clase, asegurando así la encapsulación.  
Por otro lado, se declararon algunos atributos como *públicos* para permitir su acceso directo desde otras partes del programa cuando resulte necesario.

## Clase base 

La clase *Dispositivo* se estableció como clase base, ya que concentra los atributos y métodos comunes que describen el comportamiento general de cualquier dispositivo.  En esta versión se mantiene una única clase de dispositivo para simplificar el modelo, aunque podría ampliarse en el futuro con subclases específicas.

## Relaciones de agregación

Además, se implementaron relaciones de agregación entre:

- *GestorUsuarios* y *Usuario*  
- *GestorDispositivos* y *Dispositivo*

En ambos casos, el gestor funciona como un administrador de una lista de objetos, pero no controla de manera exclusiva su existencia.  

Por ejemplo:  
- Un *Usuario* puede existir de manera independiente, aunque al ser agregado a un *GestorUsuarios* este puede administrarlo (registrar, iniciar sesión, modificar rol, listarlo, etc.).  
- Del mismo modo, un *Dispositivo* puede existir sin necesidad de un *GestorDispositivos*, aunque este último cumple el rol de gestionarlo (alta, baja, búsqueda, listado).

## Relación de asociación

Existe una relación bidireccional entre Usuario y Dispositivo, donde un usuario puede tener varios dispositivos, y cada dispositivo puede estar asociado a un usuario.
Esta relación permite que ambas clases interactúen entre sí, representando el vínculo entre los usuarios del sistema y sus dispositivos registrados.

Por último, se incluyó una relación de *asociación* entre las clases *Dispositivo* y *Automatización*, ya que ambas colaboran de manera bidireccional en los procesos de automatización.  

Esta asociación indica que:  
- Un *Dispositivo* puede estar vinculado a múltiples automatizaciones.  
- Una *Automatización* puede estar vinculada a múltiples dispositivos.  

De esta forma, comparten atributos y métodos en el desarrollo de dicha funcionalidad.

