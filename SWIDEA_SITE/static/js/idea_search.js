// 메인페이지 ajax 검색
const searchForm = document.querySelector("#search-form");
const results = document.querySelector("#idea-results");
let timer = null;
let lastRequest = 0;

async function search() {
  clearTimeout(timer);
  const query = new URLSearchParams(new FormData(searchForm)).toString();
  lastRequest += 1;
  const thisRequest = lastRequest;

  try {
    const response = await fetch(`${searchForm.dataset.searchUrl}?${query}`);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const html = await response.text();

    // 늦게 도착한 이전 응답은 무시
    if (thisRequest !== lastRequest) return;

    results.innerHTML = html;
    history.replaceState(null, "", `?${query}`);
  } catch (error) {
    if (thisRequest === lastRequest) searchForm.submit();
  }
}

// 입력이 0.3초 멈추면 검색
searchForm.elements.keyword.addEventListener("input", () => {
  clearTimeout(timer);
  timer = setTimeout(search, 300);
});

searchForm.elements.devtool.addEventListener("change", search);
searchForm.elements.sort.addEventListener("change", search);

searchForm.addEventListener("submit", (event) => {
  event.preventDefault();
  search();
});
