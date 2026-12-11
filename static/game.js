console.log("helo")

document.querySelector("#sendButton").addEventListener("click", sendToServer);
document.querySelector("#commandInput").addEventListener("keydown", sendToServer);

restartGame()

async function restartGame() {
    const response = await fetch("http://127.0.0.1:3000/terminal", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ restart: true, command: "" })
    })
    const json = await response.json()
    updateGameState(json);
}

async function sendToServer(e) {
    if (e.key !== "Enter") return;
    const command = document.querySelector("#commandInput").value;
    console.log("command", command);
    const response = await fetch("http://127.0.0.1:3000/terminal", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ command })
    })
    const json = await response.json()
    console.log(json.message)
    console.log(json)
    updateGameState(json);

    document.querySelector("#commandInput").value = "";
}

function updateGameState(json) {
    setRoom(json.currentRoom)
    mainText.textContent = json.message;
    inventoryText.textContent = json.inventory.join(", ");
    commandText.textContent = `go "` + json.roomInfo.join(`" or "`) + `"
get "item name"
use "item name"
=====================
save
load
quit`;
}

const rooms = {
  "west lake":    "loc-westlake",
  "north roads":  "loc-northroads",
  "cliffs":       "loc-cliffs",
  "top cliffs":   "loc-top-cliffs",
  "vines":        "loc-vines",
  "behind vines": "loc-behindvines",
  "boulder":      "loc-boulder",
  "south roads":  "loc-southroads",
  "east lake":    "loc-eastlake"
};

let currentRoom = "west lake";
const mainText = document.getElementById("maintext");
const inventoryText = document.getElementById("inventorytext");
const commandText = document.getElementById("commandstext");
const input = document.getElementById("commandInput");



function setRoom(name) {
  currentRoom = name;
  document.getElementById(rooms[name]).checked = true;
}

function handleCommand() {
  const cmd = input.value.trim().toLowerCase();
  input.value = "";

  if (cmd.startsWith("go ")) {
    const target = cmd.slice(3);
    if (rooms[target]) {
      setRoom(target);
    } else {
      mainText.textContent = "You can't go there.";
    }
  } else {
    mainText.textContent = "Unknown command.";
  }
}

setRoom(currentRoom);
