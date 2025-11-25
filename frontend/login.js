async function login() {
    let email = document.getElementById("email").value;
    let password = document.getElementById("password").value;

    let res = await fetch("http://127.0.0.1:5000/auth/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ email, password })
    });

    let data = await res.json();

    if (data.token) {
        // Guardar token en localStorage
        localStorage.setItem("token", data.token);

        // Redirigir al dashboard
        window.location.href = "dashboard.html";
    } else {
        alert("Credenciales incorrectas");
    }
}
