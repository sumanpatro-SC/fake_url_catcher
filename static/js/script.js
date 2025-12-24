function checkURL() {
    const url = document.getElementById("urlInput").value;
    const result = document.getElementById("result");

    fetch("/check-url", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: url })
    })
    .then(res => res.json())
    .then(data => {
        let html = `<h3>Status: ${data.status}</h3>`;
        html += `<p>Risk Score: ${data.score}</p>`;
        html += "<ul>";
        data.reasons.forEach(r => html += `<li>${r}</li>`);
        html += "</ul>";
        result.innerHTML = html;
    });
}
