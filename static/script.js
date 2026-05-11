let board = ["", "", "", "", "", "", "", "", ""];
let currentPlayer = "X";
let gameMode = null;
let gameOver = false;
let playerSymbol = "X";
let aiSymbol = "O";
let xScore = 0;
let oScore = 0;
let ties = 0;


//DOM elements
//const boardElement = document.getElementById("board");
const gameArea = document.getElementById("game-area");
//console.log(gameArea);

const cells = document.querySelectorAll(".cell");

const restartBtn = document.getElementById("restart");

const mainMenu = document.getElementById("main-menu");

const singlePlayerModes = document.getElementById("single-player-modes");

const turnIndicator = document.getElementById("turn-indicator");

const xBtn = document.getElementById("x-btn");
const oBtn = document.getElementById("o-btn");

const xScoreText = document.getElementById("x-score");
const oScoreText = document.getElementById("o-score");
const tieScoreText = document.getElementById("tie-score");

const winnerModal = document.getElementById("winner-modal");
const winnerPlayer = document.getElementById("winner-player");

const winConditions = [
    [0,1,2],
    [3,4,5],
    [6,7,8],

    [0,3,6],
    [1,4,7],
    [2,5,8],

    [0,4,8],
    [2,4,6]
];

function showSinglePlayerModes() {
    mainMenu.classList.add("hidden");
    singlePlayerModes.classList.remove("hidden");
}


function setMode(mode) {

    gameMode = mode;

    resetGame(false);

    mainMenu.classList.add("hidden");

    singlePlayerModes.classList.add("hidden");

    gameArea.classList.remove("hidden");

    updateTurnIndicator();
 
    // CPU modes
    if (
        mode === "easy" ||
        mode === "medium" ||
        mode === "hard"
    ) {

        // AI plays first if player chose O
        if (playerSymbol === "O") {

            currentPlayer = aiSymbol;

            updateTurnIndicator();

            aiMove();
        }
    }
}


function updateTurnIndicator() {

    turnIndicator.innerText = `${currentPlayer} TURN`;
}

function chooseSymbol(symbol) {

    playerSymbol = symbol;

    aiSymbol = symbol === "X" ? "O" : "X";

    currentPlayer = "X";

    xBtn.classList.remove("active");
    oBtn.classList.remove("active");

    if (symbol === "X") {
        xBtn.classList.add("active");
    } else {
        oBtn.classList.add("active");
    }
}

cells.forEach(cell => {
    cell.addEventListener("click", handleClick);
});

function renderMove(index, symbol) {

    board[index] = symbol;

    cells[index].innerText = symbol;

    cells[index].classList.add(symbol.toLowerCase());
}

async function handleClick(event) {

    const index = event.target.dataset.index;

    if (
        board[index] !== "" ||
        gameOver ||
        !gameMode
    ) {
        return;
    }

    // MULTIPLAYER
    if (gameMode === "multi") {

        await multiplayerMove(index);

        return;
    }

    // SINGLE PLAYER
    if (currentPlayer !== playerSymbol) {
        return;
    }

    renderMove(index, playerSymbol);

    if (checkWinner()) {
        return;
    }

    if (checkDraw()) {
        return;
    }

    currentPlayer = aiSymbol;

    updateTurnIndicator();

    await aiMove();
}

async function multiplayerMove(index) {

    try {

        const response = await fetch("/play-move", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                board: board,

                position: index,

                symbol: currentPlayer
            })
        });

        const data = await response.json(); //response.json() is a method that parses the JSON response from the server and returns a JavaScript object. The await keyword is used to wait for the promise returned by response is the variable that stores the Response object returned by the fetch() function.who send the http request to the server. The .json() method is called on this Response object to convert to a JavaScript object that can be easily manipulated in the code.

        // invalid move
        if (!data.valid) {
            return;
        }

        renderMove(index, currentPlayer);

        if (checkWinner()) {
            return;
        }

        if (checkDraw()) {
            return;
        }

        currentPlayer =
            currentPlayer === "X" ? "O" : "X";

        updateTurnIndicator();

    } catch (error) {

        console.log("Move Error:", error);
    }
}



function checkWinner() {

    for (let condition of winConditions) {

        const [a, b, c] = condition;

        if (
            board[a] &&
            board[a] === board[b] &&
            board[a] === board[c]
        ) {
            
            cells[a].classList.add("win");
            cells[b].classList.add("win");
            cells[c].classList.add("win");

            gameOver = true;

            if (board[a] === "X") {
                xScore++;
                xScoreText.innerText = xScore;
            } else {
                oScore++;
                oScoreText.innerText = oScore;
            }

           winnerPlayer.innerText =`${board[a]} IS THE WINNER!`;
           winnerModal.classList.remove("hidden");

            return true;
        }
    }

    return false;
}


function checkDraw() {

    if (!board.includes("")) {

        gameOver = true;

        ties++;

        tieScoreText.innerText = ties;

        winnerPlayer.innerText = "ROUND TIED";

        winnerModal.classList.remove("hidden");

        return true;
    }

    return false;
}


async function aiMove() {

    try {

        const response = await fetch(`/ai-move/${gameMode}`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json" //"This request contains JSON data"
            },

            body: JSON.stringify({
                board: board,
                ai_symbol: aiSymbol
            })
        });

        const data = await response.json();

        const index = data.move;

        if (index === undefined || board[index] !== "") {
            return;
        }

        renderMove(index, aiSymbol);
        if (checkWinner()) {
            return;
        }

        if (checkDraw()) {
            return;
        }

        currentPlayer = playerSymbol;

        updateTurnIndicator();

    } catch (error) {

        console.log("AI Error:", error);
    }
}


function clearBoard() {

    board = ["", "", "", "", "", "", "", "", ""];

    currentPlayer = "X";

    gameOver = false;

    cells.forEach(cell => {

        cell.innerText = "";

        cell.classList.remove("x");
        cell.classList.remove("o");
        cell.classList.remove("win");
    });

    updateTurnIndicator();
}


function resetGame(resetMode = true) { //for default, resetMode is true.

    clearBoard();

    winnerModal.classList.add("hidden");

    if (resetMode) {

        gameArea.classList.add("hidden");

        mainMenu.classList.remove("hidden");

        singlePlayerModes.classList.add("hidden");
    }
}


function nextRound() {

    clearBoard();

    winnerModal.classList.add("hidden");

    // AI starts if player is O
    if (
        gameMode !== "multi" &&
        playerSymbol === "O"
    ) {

        currentPlayer = aiSymbol;

        updateTurnIndicator();

        aiMove();
    }
}

restartBtn.addEventListener("click", () => {

    winnerModal.classList.add("hidden");

    clearBoard();

    // AI starts if player chose O
    if (
        gameMode !== "multi" &&
        playerSymbol === "O"
    ) {

        currentPlayer = aiSymbol;

        updateTurnIndicator();

        aiMove();
    }
});