function applyPass() {
    fetch("http://127.0.0.1:5000/apply", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            name: name.value,
            email: email.value,
            route: route.value,
            pass_type: pass_type.value
        })
    })
    .then(res => res.json())
    .then(data => alert(data.message));
}
