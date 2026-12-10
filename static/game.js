console.log("helo")

document.querySelector("#sendButton").addEventListener("click", sendToServer);
document.querySelector("#commandInput").addEventListener("keydown", sendToServer);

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
setRoom(json.currentRoom)
document.querySelector("#commandInput").value = "";

  // handleCommand();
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
const input = document.getElementById("commandInput");

function setRoom(name) {
  currentRoom = name;
  document.getElementById(rooms[name]).checked = true;
  mainText.textContent = "You are at: " + name;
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
