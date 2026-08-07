/**********************************************************************
 * ADVANCED HEROQUEST CONVERSION PROJECT
 * Version 0.1.0
 *********************************************************************/
import * as Render from "./render.js";
import * as API from "./api.js";

const contenido = document.getElementById("contenido");

const botonesMenu = document.querySelectorAll(".sidebar button");

/**********************************************************************
 * INICIALIZACIÓN
 *********************************************************************/

window.addEventListener("DOMContentLoaded", iniciarAplicacion);

function iniciarAplicacion() {

    configurarMenu();

    mostrarInicio();

}

/**********************************************************************
 * MENÚ
 *********************************************************************/

function configurarMenu() {

    botonesMenu.forEach(boton => {

        boton.addEventListener("click", () => {

            botonesMenu.forEach(b => b.classList.remove("active"));

            boton.classList.add("active");

            const vista = boton.dataset.view;

            cambiarVista(vista);

        });

    });

}

/**********************************************************************
 * CAMBIO DE VISTA
 *********************************************************************/

async function cambiarVista(vista) {

    switch (vista) {

        case "inicio":
            mostrarInicio();
            break;

        case "heroes":
            await mostrarHeroes();
            break;

        case "enemigos":
            await mostrarEnemigos();
            break;

        case "equipo":
            await mostrarEquipo();
            break;

        case "artefactos":
            await mostrarArtefactos();
            break;

        case "combate":
            mostrarCombate();
            break;

        case "reglas":
            mostrarReglas();
            break;

        default:
            mostrarInicio();

    }

}

/**********************************************************************
 * INICIO
 *********************************************************************/

function mostrarInicio() {

   contenido.innerHTML = Render.renderInicio();

}

/**********************************************************************
 * HÉROES
 *********************************************************************/

async function mostrarHeroes() {

    contenido.innerHTML = `
        <div class="card">
            <h2>Héroes</h2>
            <p>Disponible en la versión 0.2</p>
        </div>
    `;

}

/**********************************************************************
 * ENEMIGOS
 *********************************************************************/

async function mostrarEnemigos() {

   const enemigos = await API.obtenerEnemigos();

    contenido.innerHTML = Render.renderListaEnemigos(enemigos);

}

/**********************************************************************
 * EQUIPO
 *********************************************************************/

async function mostrarEquipo(){

    contenido.innerHTML = `
        <div class="card">
            <h2>Equipo</h2>
            <p>Disponible en la versión 0.3</p>
        </div>
    `;

}

/**********************************************************************
 * ARTEFACTOS
 *********************************************************************/

async function mostrarArtefactos(){

    contenido.innerHTML = `
        <div class="card">
            <h2>Artefactos</h2>
            <p>Disponible en la versión 0.3</p>
        </div>
    `;

}

/**********************************************************************
 * COMBATE
 *********************************************************************/

function mostrarCombate(){

    contenido.innerHTML = `
        <div class="card">
            <h2>Matriz de Combate</h2>
            <p>Disponible en la versión 0.4</p>
        </div>
    `;

}

/**********************************************************************
 * REGLAS
 *********************************************************************/

function mostrarReglas(){

    contenido.innerHTML = `
        <div class="card">
            <h2>Reglas de Conversión</h2>
            <p>Disponible en la versión 0.5</p>
        </div>
    `;

}