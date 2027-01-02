// 찜하기, 관심도 조절
// CSRF_TOKEN, IS_LOGGED_IN, LOGIN_URL은 base.html에 있음

function goToLogin() {
  const here = location.pathname + location.search;
  location.href = `${LOGIN_URL}?next=${encodeURIComponent(here)}`;
}

async function sendPost(url, data = {}) {
  try {
    const response = await fetch(url, {
      method: "POST",
      headers: { "X-CSRFToken": CSRF_TOKEN },
      body: new URLSearchParams(data),
    });

    // 세션이 끊겨 로그인 페이지로 넘어간 경우
    if (response.redirected) {
      goToLogin();
      return null;
    }
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return await response.json();
  } catch (error) {
    alert("처리하지 못했어요. 새로고침한 뒤 다시 시도해 주세요.");
    return null;
  }
}

async function toggleStar(button) {
  const result = await sendPost(button.dataset.url);
  if (!result) return;

  // 마이페이지에는 같은 아이디어가 두 번 나올 수 있음
  const id = button.dataset.idea;
  document.querySelectorAll(`.star[data-idea="${id}"]`).forEach((star) => {
    star.classList.toggle("on", result.starred);
    star.setAttribute("aria-pressed", result.starred);
  });
  document.querySelectorAll(`.star-count[data-idea="${id}"]`).forEach((count) => {
    count.textContent = result.star_count;
  });
}

async function changeInterest(button) {
  const result = await sendPost(button.dataset.url, { change: button.dataset.change });
  if (!result) return;

  const id = button.parentElement.querySelector(".interest-value").dataset.idea;
  document.querySelectorAll(`.interest-value[data-idea="${id}"]`).forEach((value) => {
    value.textContent = result.interest;
  });
}

// ajax 검색으로 새로 생긴 카드에서도 동작하도록 document에 연결
document.addEventListener("click", async (event) => {
  const button = event.target.closest(".star, .interest-button");
  if (!button) return;

  if (!IS_LOGGED_IN) {
    goToLogin();
    return;
  }

  button.disabled = true;
  if (button.classList.contains("star")) {
    await toggleStar(button);
  } else {
    await changeInterest(button);
  }
  button.disabled = false;
});
