// 🔍 Disease Prediction
async function predict() {
    const fileInput = document.getElementById("imageInput");
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select an image");
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("http://127.0.0.1:4000/predict", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    document.getElementById("result").innerHTML = `
        <p><b>Disease:</b> ${data.disease}</p>
        <p><b>Confidence:</b> ${data.confidence}</p>
        <p><b>Advice:</b> ${data.advice}</p>
    `;
}


// 💬 Chatbot
async function askBot() {
    const query = document.getElementById("chatInput").value;

    const response = await fetch("http://127.0.0.1:3000/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ query: query })
    });

    const data = await response.json();

    document.getElementById("chatResult").innerHTML = `
        <p><b>Answer:</b> ${data[0].answer}</p>
    `;
}