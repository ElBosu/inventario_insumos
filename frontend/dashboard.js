// Comprobar si hay token. Si no, mandar a login.
let token = localStorage.getItem("token");
if (!token) {
    window.location.href = "login.html";
}

/****************************
 * Cerrar sesión
 ****************************/
function cerrarSesion() {
    localStorage.removeItem("token");
    window.location.href = "login.html";
}

/****************************
 * CRUD CATEGORÍAS
 ****************************/
async function crearCategoria() {
    let nombre = document.getElementById("cat_nombre").value;
    let descripcion = document.getElementById("cat_desc").value;

    await fetch("http://127.0.0.1:5000/categorias/", {
        method: "POST",
        headers: {
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ nombre, descripcion })
    });

    listarCategorias();
}

async function listarCategorias() {
    let res = await fetch("http://127.0.0.1:5000/categorias/", {
        headers: {"Authorization": "Bearer " + token}
    });

    let data = await res.json();
    let tabla = document.getElementById("tablaCategorias");

    tabla.innerHTML = "";

    data.forEach(cat => {
        tabla.innerHTML += `
            <tr>
                <td>${cat.id}</td>
                <td>${cat.nombre}</td>
                <td>${cat.descripcion}</td>
                <td>
                    <button onclick="eliminarCategoria(${cat.id})">Eliminar</button>
                </td>
            </tr>
        `;
    });

    cargarCategoriasEnSelect();
}

async function eliminarCategoria(id) {
    await fetch("http://127.0.0.1:5000/categorias/" + id, {
        method: "DELETE",
        headers: {"Authorization": "Bearer " + token}
    });
    listarCategorias();
}

/****************************
 * CRUD INSUMOS
 ****************************/
async function cargarCategoriasEnSelect() {
    let res = await fetch("http://127.0.0.1:5000/categorias/", {
        headers: {"Authorization": "Bearer " + token}
    });

    let data = await res.json();
    let select = document.getElementById("ins_categoria");

    select.innerHTML = `<option value="">Sin categoría</option>`;

    data.forEach(cat => {
        select.innerHTML += `<option value="${cat.id}">${cat.nombre}</option>`;
    });
}

async function crearInsumo() {
    let nombre = document.getElementById("ins_nombre").value;
    let descripcion = document.getElementById("ins_desc").value;
    let cantidad = document.getElementById("ins_cant").value;
    let categoria_id = document.getElementById("ins_categoria").value || null;

    await fetch("http://127.0.0.1:5000/insumos/", {
        method: "POST",
        headers: {
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ nombre, descripcion, cantidad, categoria_id })
    });

    listarInsumos();
}

async function listarInsumos() {
    let res = await fetch("http://127.0.0.1:5000/insumos/", {
        headers: {"Authorization": "Bearer " + token}
    });

    let data = await res.json();
    let tabla = document.getElementById("tablaInsumos");

    tabla.innerHTML = "";

    data.forEach(ins => {
        tabla.innerHTML += `
            <tr>
                <td>${ins.id}</td>
                <td>${ins.nombre}</td>
                <td>${ins.descripcion}</td>
                <td>${ins.cantidad}</td>
                <td>${ins.categoria || 'Sin categoría'}</td>
                <td>
                    <button onclick="eliminarInsumo(${ins.id})">Eliminar</button>
                </td>
            </tr>
        `;
    });
}

async function eliminarInsumo(id) {
    await fetch("http://127.0.0.1:5000/insumos/" + id, {
        method: "DELETE",
        headers: {"Authorization": "Bearer " + token}
    });

    listarInsumos();
}

// Cargar datos al entrar al dashboard
listarCategorias();
listarInsumos();
