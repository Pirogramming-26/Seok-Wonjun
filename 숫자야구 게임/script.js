const gameState = {
  answer: [],
  attempts: 9,
};

const inputs = document.querySelectorAll(".input-field");
const submitBtn = document.querySelector(".submit-button");
const resultImg = document.getElementById("game-result-img");
const attemptsEl = document.getElementById("attempts");
const resultsEl = document.getElementById("results");

function makeAnswer() {
  const numbers = [];

  for (let i = 0; numbers.length < 3; i++) {
    const randomNumber = Math.floor(Math.random() * 10);

    if (!numbers.includes(randomNumber)) {
      numbers.push(randomNumber);
    }
  }

  return numbers;
}

function clearInputs() {
  inputs.forEach((input) => {
    input.value = "";
  });
}

function startGame() {
  gameState.answer = makeAnswer();
  gameState.attempts = 9;

  attemptsEl.textContent = gameState.attempts;
  resultsEl.textContent = "";
  resultsEl.style.width = "100%";
  clearInputs();
}

function addResult(numbers, strike, ball) {
  const row = document.createElement("div");
  const left = document.createElement("div");
  const colon = document.createElement("div");
  const right = document.createElement("div");

  row.classList.add("check-result");
  row.style.justifyContent = "space-between";
  left.classList.add("left");
  right.classList.add("right");

  left.textContent = `${numbers[0]} ${numbers[1]} ${numbers[2]}`;
  colon.textContent = ":";

  if (strike === 0 && ball === 0) {
    right.innerHTML = `<div class="num-result out">O</div>`;
  } else {
    right.innerHTML = `${strike} <div class="num-result strike">S</div> ${ball} <div class="num-result ball">B</div>`;
  }

  row.appendChild(left);
  row.appendChild(colon);
  row.appendChild(right);
  resultsEl.appendChild(row);
}

function finishGame(imageName) {
  resultImg.setAttribute("src", imageName);
  submitBtn.setAttribute("disabled", "");
}

function check_numbers() {
  if (inputs[0].value === "" || inputs[1].value === "" || inputs[2].value === "") {
    clearInputs();
    return;
  }

  const numbers = [];
  inputs.forEach((input) => {
    numbers.push(Number(input.value));
  });

  let strike = 0;
  let ball = 0;

  for (let i = 0; i < numbers.length; i++) {
    if (numbers[i] === gameState.answer[i]) {
      strike += 1;
    } else if (gameState.answer.includes(numbers[i])) {
      ball += 1;
    }
  }

  gameState.attempts -= 1;
  attemptsEl.textContent = gameState.attempts;
  addResult(numbers, strike, ball);
  clearInputs();

  if (strike === 3) {
    finishGame("success.png");
  } else if (gameState.attempts === 0) {
    finishGame("fail.png");
  }
}

startGame();
