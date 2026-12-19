
const preguntas = [
    { id: "enciende", texto: "¿La computadora enciende normalmente?" },
    { id: "imagen", texto: "¿La computadora muestra imagen en el monitor?" },
    { id: "arranque", texto: "¿El sistema operativo inicia correctamente?" },
    { id: "lenta", texto: "¿La computadora presenta lentitud?" },
    { id: "calienta", texto: "¿La computadora se sobrecalienta?" },
    { id: "reinicia", texto: "¿La computadora se reinicia inesperadamente?" },
    { id: "internet", texto: "¿La computadora tiene conexión a Internet?" },
    { id: "sonido", texto: "¿El sonido funciona correctamente?" }
];

let respuestas = {};

const contenedor = document.getElementById("preguntas-container");

function mostrarSeccion(seccion) {
    document.querySelectorAll(".page-section").forEach(pagina => {
        pagina.classList.remove("active");
    });

    document.querySelectorAll(".nav-link").forEach(link => {
        link.classList.remove("active");
    });

    document.getElementById(seccion).classList.add("active");

    const enlace = document.querySelector(`[data-section="${seccion}"]`);
    if (enlace) enlace.classList.add("active");

    const nombres = {
        inicio: "Panel principal",
        diagnostico: "Diagnóstico",
        conocimiento: "Base de conocimientos"
    };

    document.getElementById("page-title").textContent = nombres[seccion];
    document.getElementById("page-name").textContent = nombres[seccion];
}

document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", event => {
        event.preventDefault();
        mostrarSeccion(link.dataset.section);
    });
});

function cargarPreguntas() {
    contenedor.innerHTML = "";

    preguntas.forEach((pregunta, index) => {
        const elemento = document.createElement("div");
        elemento.className = "question-item";

        elemento.innerHTML = `
            <p><strong>${index + 1}.</strong> ${pregunta.texto}</p>
            <div class="answer-options">
                <button class="answer-button" data-value="true">Sí</button>
                <button class="answer-button" data-value="false">No</button>
            </div>
        `;

        elemento.querySelectorAll(".answer-button").forEach(boton => {
            boton.addEventListener("click", () => {
                respuestas[pregunta.id] = boton.dataset.value === "true";

                elemento.querySelectorAll(".answer-button").forEach(b => {
                    b.classList.remove("selected");
                });

                boton.classList.add("selected");

                actualizarProgreso();
            });
        });

        contenedor.appendChild(elemento);
    });

    actualizarProgreso();
}

function actualizarProgreso() {
    const total = Object.keys(respuestas).length;
    const porcentaje = (total / preguntas.length) * 100;

    document.getElementById("progress-text").textContent =
        `${total} de ${preguntas.length}`;

    document.getElementById("progress-fill").style.width =
        `${porcentaje}%`;

    document.getElementById("analizar-btn").disabled =
        total !== preguntas.length;
}

async function analizarEquipo() {
    const mensaje = document.getElementById("mensaje-error");
    mensaje.textContent = "";

    try {
        const respuesta = await fetch("/api/diagnosticar", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(respuestas)
        });

        const datos = await respuesta.json();

        if (!respuesta.ok) {
            throw new Error(datos.error || "No se pudo realizar el diagnóstico.");
        }

        document.getElementById("resultado-falla").textContent =
            datos.falla;

        document.getElementById("resultado-solucion").textContent =
            datos.solucion;

        document.getElementById("formulario-diagnostico").classList.add("hidden");
        document.getElementById("resultado").classList.remove("hidden");

        document.getElementById("resultado").scrollIntoView({
            behavior: "smooth"
        });

    } catch (error) {
        mensaje.textContent = error.message;
    }
}

function nuevoDiagnostico() {
    respuestas = {};

    document.getElementById("resultado").classList.add("hidden");
    document.getElementById("formulario-diagnostico").classList.remove("hidden");

    cargarPreguntas();
    document.getElementById("mensaje-error").textContent = "";
}

async function cargarConocimiento() {
    const contenedor = document.getElementById("conocimiento-container");

    try {
        const respuesta = await fetch("/api/conocimiento");

        if (!respuesta.ok) {
            throw new Error("No se pudo cargar la base de conocimientos.");
        }

        const datos = await respuesta.json();

        document.getElementById("total-reglas").textContent =
            Object.keys(datos).length;

        contenedor.innerHTML = "";

        Object.values(datos).forEach(regla => {
            const tarjeta = document.createElement("div");
            tarjeta.className = "knowledge-card";

            const titulo = document.createElement("h3");
            titulo.textContent = regla.falla;

            const etiqueta = document.createElement("strong");
            etiqueta.textContent = "Solución recomendada";

            const solucion = document.createElement("p");
            solucion.textContent = regla.solucion;

            tarjeta.append(titulo, etiqueta, solucion);
            contenedor.appendChild(tarjeta);
        });

    } catch (error) {
        contenedor.textContent = error.message;
    }
}

document.getElementById("analizar-btn").addEventListener(
    "click",
    analizarEquipo
);

document.getElementById("reiniciar-btn").addEventListener(
    "click",
    nuevoDiagnostico
);

cargarPreguntas();
cargarConocimiento();
