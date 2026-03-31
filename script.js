const fileInput = document.getElementById("fileInput");
const preview = document.getElementById("preview");
const loader = document.getElementById("loader");
const resultDiv = document.getElementById("result");

/* Show image preview */
fileInput.addEventListener("change", () => {
    const file = fileInput.files[0];
    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }
});

/* Upload & predict */
async function uploadImage() {
    const file = fileInput.files[0];

    if (!file) {
        alert("Please select an image first!");
        return;
    }

    loader.style.display = "block";
    resultDiv.innerHTML = "";

    let formData = new FormData();
    formData.append("file", file);

    try {
        const response = await fetch("http://127.0.0.1:5000/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        loader.style.display = "none";

        if (data.food) {
            resultDiv.innerHTML = `
                <h3>🍽 ${data.food.toUpperCase()}</h3>
                <p>🔥 Calories: ${data.calories}</p>
                <p>💡 ${data.tip}</p>
                <small>Confidence: ${(data.confidence * 100).toFixed(2)}%</small>
            `;
        } else {
            resultDiv.innerHTML = `<p>❌ ${data.message}</p>`;
        }

    } catch (error) {
        loader.style.display = "none";
        resultDiv.innerHTML = "<p>⚠️ Error connecting to server</p>";
    }
}