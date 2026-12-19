# PC_EXPERT – Sistema Experto para Diagnóstico de Computadoras

## Descripción del proyecto

PC_EXPERT es un sistema experto desarrollado en Python que permite identificar posibles fallas en una computadora mediante un conjunto de preguntas relacionadas con su funcionamiento.

El sistema utiliza una base de conocimientos y un motor de inferencia que analiza las respuestas del usuario para determinar posibles problemas y proporcionar recomendaciones de solución.

El proyecto cuenta con una interfaz web sencilla e intuitiva que facilita la interacción con el usuario.

## Objetivo general

Desarrollar un sistema experto capaz de identificar problemas comunes en computadoras y proporcionar posibles soluciones mediante el uso de reglas de conocimiento.

## Funcionalidades principales

- Diagnóstico de problemas de encendido.
- Identificación de fallas de video.
- Detección de problemas de arranque del sistema.
- Identificación de bajo rendimiento.
- Detección de sobrecalentamiento.
- Diagnóstico de reinicios inesperados.
- Identificación de problemas de conexión a Internet.
- Detección de problemas de audio.
- Consulta de la base de conocimientos.
- Presentación de posibles soluciones para cada diagnóstico.

## Tecnologías utilizadas

- **Python:** Lenguaje de programación principal.
- **Flask:** Framework para desarrollar la aplicación web.
- **HTML5:** Estructura de la interfaz.
- **CSS3:** Diseño y estilos visuales.
- **JavaScript:** Interactividad de la aplicación.
- **Gunicorn:** Servidor para ejecutar la aplicación en producción.
- **GitHub:** Control de versiones y almacenamiento del proyecto.
- **Render:** Plataforma de despliegue web.

## Estructura del proyecto

```text
PC_EXPERT/
│
├── app.py
├── motor.py
├── conocimiento.py
├── diagnostico.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── css/
    │   └── style.css
    │
    └── js/
        └── script.js
```

## Instalación y ejecución local

### 1. Clonar el repositorio

```bash
git clone https://github.com/Rosbelumanzor/Python-Proyect.git
```

### 2. Entrar en la carpeta del proyecto

```bash
cd Python-Proyect
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python app.py
```

### 5. Abrir en el navegador

```text
http://127.0.0.1:5000
```

## Funcionamiento del sistema

El usuario responde una serie de preguntas sobre el estado de su computadora.

Posteriormente, el motor de diagnóstico procesa las respuestas y consulta las reglas establecidas en la base de conocimientos.

Finalmente, el sistema presenta el posible problema identificado y una recomendación para solucionarlo.

## Despliegue

La aplicación está preparada para su despliegue mediante Render.

**Comando de instalación:**

```bash
pip install -r requirements.txt
```

**Comando de inicio:**

```bash
gunicorn app:app
```

## Autor

**Rosbel José Umanzor Pleytez**

Proyecto académico – Ingeniería de Sistemas.

## Nota

PC_EXPERT es una herramienta de diagnóstico orientativo. Los resultados representan posibles causas de fallas y no sustituyen una revisión técnica especializada.

---
**PC_EXPERT – Sistema Experto para Diagnóstico de Computadoras.**
