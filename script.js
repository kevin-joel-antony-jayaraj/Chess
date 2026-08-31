const official_url = "http://127.0.0.1:8000";

const form = document.getElementById("move_form");
form.addEventListener("submit",  async function(event) {
    event.preventDefault(); // Prevent the form from submitting normally
    const move = document.getElementById("user-input").value;
    const result = await sendMove(move);
    if(result.ok) {
        document.getElementById("board_display").textContent = result.board;
        document.getElementById("turn_display").textContent = "Turn: " + result.turn;
        document.getElementById("status_display").textContent = "Status: " + result.status;
    } else {
        document.getElementById("status_display").textContent = "Status: " + result.detail;
    }

});


async function sendMove(move) {
    const move_url = `${official_url}/move`
    const response = await fetch(move_url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ move: move })
    });
    const data = await response.json();
    data.ok = response.ok;
    return data;
}

const reset = document.getElementById("reset_button");
reset.addEventListener("click",  async function(event) {
    const result = await resetBoard();
    if(result.ok) {
        document.getElementById("board_display").textContent = result.board;
        document.getElementById("turn_display").textContent = "Turn: " + result.turn;
        document.getElementById("status_display").textContent = "Status: " + result.status;
    } else {
        document.getElementById("status_display").textContent = "Status: " + result.detail;
    }

});


async function resetBoard() {
    const reset_url = `${official_url}/reset`
    const response = await fetch(reset_url, {
        method: "POST",
    });
    const data = await response.json();
    data.ok = response.ok;
    return data;
}

let light = false;

letters = ["a", "b", "c", "d", "e", "f", "g", "h"];

for (let i = 0; i <= 7; i++) {
    if (light) {
        light = false;
    } else {
        light = true;
    }

    for (let j = 8; j >= 1; j--) {
        const square_id = `${letters[i]}${j}`;
        const square = document.createElement("button")
        square.dataset.square = square_id;
        if(light) {
            square.classList.add("light-square");
            light = false;
        } else {
            square.classList.add("dark-square");
            light = true;
        }
        document.getElementById("board").appendChild(square);

    }
}




/*
this is a loop to seed the HTML board with the codes so it 
can be interacted with by the user. 
*/
