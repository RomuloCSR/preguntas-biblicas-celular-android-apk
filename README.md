# Preguntas Bíblicas – App para celular Android

Un juego bíblico gratis para su celular Android: 1338 preguntas de los 66 libros de la Biblia.

## 📱 [DESCARGAR PARA ANDROID (toque aquí)](https://github.com/RomuloCSR/preguntas-biblicas-celular-android-apk/releases/latest/download/PreguntasBiblicas.apk)

**Gratis • Sin anuncios • Funciona sin internet • Siempre la versión más nueva**

**Compártalo:** copie este enlace y envíelo por WhatsApp:

```
https://github.com/RomuloCSR/preguntas-biblicas-celular-android-apk/releases/latest/download/PreguntasBiblicas.apk
```

---

## Cómo instalar (Android 7 o más nuevo)

1. En su celular, toque **DESCARGAR PARA ANDROID** arriba. Se descarga el archivo `PreguntasBiblicas.apk`.
2. Abra el archivo descargado (desde la notificación o desde la carpeta *Descargas*).
3. Si el celular pide permitir instalaciones de este origen (por ejemplo, desde Chrome o Archivos), toque **Configuración**, active **Permitir de esta fuente** y vuelva.
4. Toque **Instalar**.
5. Abra **Preguntas Bíblicas** desde sus aplicaciones.

> **¿Ya tiene la app?** Descárguela e instálela otra vez sobre la anterior. No necesita desinstalarla.

### ¿Es seguro? (sobre el aviso al instalar)

Sí. Android muestra un aviso para toda app que no viene de Play Store. Si **Google Play Protect** muestra un aviso, toque **Más detalles** y después **Instalar de todos modos**.

* La app es gratis y no se vende en ninguna tienda. Esa es la única razón del aviso.
* La app **no pide permisos**: ni contactos, ni cámara, ni ubicación, ni archivos.
* Todo el código está abierto en esta página, para que cualquiera lo compruebe.

---

## Qué hace la app

* **1338 preguntas** de los 66 libros de la Biblia.
* Juegue **General**, **Antiguo Testamento**, **Nuevo Testamento** o **por libro**.
* **3 respuestas** y una es correcta. Si tiene dudas, la **pista** muestra el versículo.
* Después de responder, lea el **versículo** y el **aprendizaje**.
* **Resultado final** al terminar cada ronda y un próximo desafío, siempre un poco mayor.
* Las preguntas salen **sin repetir**, y su progreso se guarda en el celular.
* **4 colores** y modo **claro u oscuro**.
* Botón **Recomendar la app** para enviarla por WhatsApp.
* **Texto bíblico:** Reina-Valera 1909 (ortografía actualizada), una Biblia en español de dominio público. Solo se actualizó la ortografía del texto de 1909 (por ejemplo, «fué» pasó a «fue»); las palabras y el sentido no cambiaron. Proyecto: [reina-valera-1909-ortografia-actualizada](https://github.com/RomuloCSR/reina-valera-1909-ortografia-actualizada).
* **Gratis, sin anuncios, sin registro, sin recoger datos, y funciona sin internet.**

## Enlaces

* **Juegue en el sitio:** [biblialivre.app.br/preguntas-biblicas](https://www.biblialivre.app.br/preguntas-biblicas/)
* **Preguntas Bíblicas para Windows:** [preguntas-biblicas-windows-app](https://github.com/RomuloCSR/preguntas-biblicas-windows-app)
* **Preguntas Bíblicas para Linux:** [preguntas-biblicas-linux-app](https://github.com/RomuloCSR/preguntas-biblicas-linux-app)

**¿Encontró un error?** Avise solo por GitHub, en la pestaña [Issues](https://github.com/RomuloCSR/preguntas-biblicas-celular-android-apk/issues). Escriba el libro, la pregunta y lo que está mal.

**Donativos voluntarios al ministerio por PayPal:** rocosari@gmail.com

---

## Para desarrolladores

Todo lo que la app necesita está en este repositorio; no se lee nada de otras carpetas.

| Carpeta / archivo | Qué es |
|---|---|
| `ui/` | la pantalla del juego (HTML, CSS y JavaScript); `ui/dados/perguntas.js` es generado, no lo edite a mano |
| `android/` | el proyecto Android (Kotlin, WebView); `android/montar-apk.sh` construye y comprueba el APK |
| `dados/preguntas-es/` | las preguntas, un archivo JSON por libro (01-GEN a 66-REV) |
| `dados/site/` | `livros.js` (nombres de los libros) y `todas.js` (referencia y texto del versículo, Reina-Valera 1909 con ortografía actualizada), copiados del sitio |
| `fontes/rv1909-actualizada/` | el texto Reina-Valera 1909 con ortografía actualizada (CC0), del proyecto [reina-valera-1909-ortografia-actualizada](https://github.com/RomuloCSR/reina-valera-1909-ortografia-actualizada); vea su `LEIA-ME.md` |
| `ferramentas/gerar_dados.py` | genera `ui/dados/perguntas.js` a partir de `dados/` |
| `ferramentas/conferir_dados.py` | compara `ui/dados/perguntas.js` campo por campo con `dados/`, y cada versículo con `fontes/rv1909-actualizada/` |
| `ferramentas/gerar-icones.ps1` | genera los íconos de Android a partir de `ui/imagens/icone.png` |
| `ferramentas/teste-sorteio.html` | prueba del sorteo de preguntas y del flujo de la pantalla (ábralo en un navegador) |

**Construir y comprobar** (PowerShell, en la raíz del repositorio; necesita WSL Ubuntu con el Android SDK en `~/android-sdk`):

```powershell
wsl -e sh -c "python3 -B ferramentas/gerar_dados.py && python3 -B ferramentas/conferir_dados.py"
wsl -e bash android/montar-apk.sh
```

La comprobación debe decir `RESULTADO: OK, iguais`. El APK va a `release-1.1\PreguntasBiblicas.apk` (fuera de git), firmado con la
clave debug del Android SDK de la máquina de compilación, y el script muestra la firma, los datos del paquete, los permisos y el SHA-256.

ID de la app `br.app.biblialivre.preguntasbiblicas`, versión 1.1 (código 2), Android 7 o más nuevo, sin permisos.

## Licencia

El código y las preguntas están bajo la [GNU GPL v3](LICENSE). Los versículos bíblicos vienen de un texto de dominio público.
