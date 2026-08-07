/**********************************************************************
 * AHQ CONVERSION PROJECT
 * RENDER.JS
 *
 * Todas las funciones que generan HTML de la aplicación.
 *********************************************************************/

/**********************************************************************
 * Tarjeta de inicio
 *********************************************************************/
export function renderInicio() {

    return `

        <div class="card">

            <h2>Bienvenido</h2>

            <p>

                Bienvenido al Compendio de Conversión
                <strong>HeroQuest → Advanced HeroQuest</strong>.

            </p>

            <br>

            <p>

                Utiliza el menú lateral para consultar héroes,
                monstruos, equipo y reglas.

            </p>

        </div>

    `;

}

/**********************************************************************
 * Lista de enemigos
 *********************************************************************/
export function renderListaEnemigos(enemigos) {

    let html = `

        <div class="card">

            <h2>Bestiario</h2>

            <table>

                <thead>

                    <tr>

                        <th>Nombre</th>

                        <th>Combatir</th>

                        <th>Defensa</th>

                        <th>Heridas</th>

                    </tr>

                </thead>

                <tbody>

    `;

    for (const key in enemigos) {

        const e = enemigos[key];

        html += `

            <tr class="enemigo-row"
                data-enemigo="${key}">

                <td>${e.nombre ?? capitalizar(key)}</td>

                <td>${e.C}</td>

                <td>${e.Def}</td>

                <td>${e.H}</td>

            </tr>

        `;

    }

    html += `

                </tbody>

            </table>

        </div>

    `;

    return html;

}

/**********************************************************************
 * Ficha de un enemigo
 *********************************************************************/
export function renderFichaEnemigo(nombre, enemigo) {

    return `

    <div class="card">

        <h2>${enemigo.nombre ?? capitalizar(nombre)}</h2>

        <div class="stats">

            ${stat("MOV", enemigo.M)}
            ${stat("COM", enemigo.C)}
            ${stat("DIS", enemigo.D)}
            ${stat("DEF", enemigo.Def)}
            ${stat("FUE", enemigo.F)}
            ${stat("HER", enemigo.H)}
            ${stat("ATA", enemigo.A)}
            ${stat("VAL", enemigo.V)}

        </div>

        <h3>Reglas especiales</h3>

        <p>${enemigo.reglas}</p>

    </div>

    `;

}

/**********************************************************************
 * Lista de héroes
 *********************************************************************/
export function renderListaHeroes(heroes){

    let html = `

        <div class="card">

            <h2>Héroes</h2>

            <table>

                <thead>

                    <tr>

                        <th>Nombre</th>

                        <th>Combatir</th>

                        <th>Defensa</th>

                        <th>Heridas</th>

                    </tr>

                </thead>

                <tbody>

    `;

    for(const key in heroes){

        const h = heroes[key];

        html += `

            <tr>

                <td>${h.nombre}</td>

                <td>${h.C}</td>

                <td>${h.Def}</td>

                <td>${h.H}</td>

            </tr>

        `;

    }

    html += `

                </tbody>

            </table>

        </div>

    `;

    return html;

}

/**********************************************************************
 * Tarjeta estadística
 *********************************************************************/
function stat(nombre, valor){

    return `

        <div class="stat">

            <span class="titulo">${nombre}</span>

            <span class="valor">${valor}</span>

        </div>

    `;

}

/**********************************************************************
 * Capitalizar texto
 *********************************************************************/
function capitalizar(texto){

    return texto

        .replaceAll("_"," ")

        .replace(/\b\w/g,l=>l.toUpperCase());

}