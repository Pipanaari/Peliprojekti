console.log("helo")

document.querySelector("#sendButton").addEventListener("click", async e => {
    const command = document.querySelector("#commandInput").value;
    const response = await fetch("http://127.0.0.1:3000/terminal", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ command })
    })
    const json = await response.json()
    console.log(json.message)
})