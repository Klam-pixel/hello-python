const STORAGE_KEY = "python-practice-flashcards-v1";

const ui = {
  weekNav: document.querySelector("#week-nav"),
  deckEyebrow: document.querySelector("#deck-eyebrow"),
  deckTitle: document.querySelector("#deck-title"),
  deckDescription: document.querySelector("#deck-description"),
  currentNumber: document.querySelector("#current-number"),
  deckCount: document.querySelector("#deck-count"),
  progress: document.querySelector(".session-progress"),
  sessionTrack: document.querySelector("#session-track"),
  masteredCount: document.querySelector("#mastered-count"),
  masteredTrack: document.querySelector("#mastered-track"),
  sessionMastered: document.querySelector("#session-mastered"),
  flashcard: document.querySelector("#flashcard"),
  cardSideLabel: document.querySelector("#card-side-label"),
  cardWeek: document.querySelector("#card-week"),
  cardTitle: document.querySelector("#card-title"),
  cardQuestion: document.querySelector("#card-question"),
  answer: document.querySelector("#answer-content"),
  cardSource: document.querySelector("#card-source"),
  flipHint: document.querySelector("#flip-hint"),
  controls: document.querySelector("#controls"),
  ratingRow: document.querySelector("#rating-row"),
  previous: document.querySelector("#previous-button"),
  next: document.querySelector("#next-button"),
  reveal: document.querySelector("#reveal-button"),
  again: document.querySelector("#again-button"),
  got: document.querySelector("#got-button"),
  toast: document.querySelector("#toast"),
  helpDialog: document.querySelector("#help-dialog"),
};

let cards = [];
let deck = [];
let selectedWeek = "all";
let currentIndex = 0;
let isRevealed = false;
let mastered = readProgress();
let toastTimeout;

function readProgress() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    return new Set(Array.isArray(saved.mastered) ? saved.mastered : []);
  } catch {
    return new Set();
  }
}

function saveProgress() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify({ mastered: [...mastered] }));
  } catch {
    showToast("Progress could not be saved in this browser.");
  }
  renderProgress();
}

function showToast(message) {
  ui.toast.textContent = message;
  ui.toast.classList.add("show");
  window.clearTimeout(toastTimeout);
  toastTimeout = window.setTimeout(() => ui.toast.classList.remove("show"), 2300);
}

function makeWeekNavigation() {
  const totalWeeks = Math.max(...cards.map((card) => card.week));
  const options = [{ key: "all", label: "All practices", count: cards.length }];
  for (let week = 1; week <= totalWeeks; week += 1) {
    options.push({
      key: String(week),
      label: `Week ${week}`,
      count: cards.filter((card) => card.week === week).length,
    });
  }

  ui.weekNav.replaceChildren(...options.map((option) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "week-link";
    button.dataset.week = option.key;
    button.setAttribute("aria-current", String(option.key === selectedWeek));
    button.innerHTML = `<span class="week-name"><span class="week-orb" aria-hidden="true"></span>${option.label}</span><span class="week-count">${option.count}</span>`;
    button.addEventListener("click", () => selectWeek(option.key));
    return button;
  }));
}

function selectWeek(week) {
  selectedWeek = week;
  deck = cards.filter((card) => week === "all" || card.week === Number(week));
  currentIndex = 0;
  isRevealed = false;
  makeWeekNavigation();
  renderCard();
}

function currentCard() {
  return deck[currentIndex];
}

function formatInlineCode(text) {
  const fragment = document.createDocumentFragment();
  const parts = text.split(/(`[^`]+`)/g);
  for (const part of parts) {
    if (part.startsWith("`") && part.endsWith("`")) {
      const code = document.createElement("code");
      code.textContent = part.slice(1, -1);
      fragment.append(code);
    } else {
      fragment.append(document.createTextNode(part));
    }
  }
  return fragment;
}

function renderAnswer(text) {
  const fragment = document.createDocumentFragment();
  const codeBlocks = /```(?:python)?\s*\n([\s\S]*?)```/g;
  let lastIndex = 0;
  let match;

  function appendParagraphs(value) {
    for (const textPart of value.trim().split(/\n\s*\n/)) {
      if (!textPart) continue;
      const paragraph = document.createElement("p");
      paragraph.append(formatInlineCode(textPart));
      fragment.append(paragraph);
    }
  }

  while ((match = codeBlocks.exec(text)) !== null) {
    appendParagraphs(text.slice(lastIndex, match.index));
    const pre = document.createElement("pre");
    pre.className = "answer-code";
    const code = document.createElement("code");
    code.textContent = match[1].replace(/\n$/, "");
    pre.append(code);
    fragment.append(pre);
    lastIndex = codeBlocks.lastIndex;
  }
  appendParagraphs(text.slice(lastIndex));
  ui.answer.replaceChildren(fragment);
}

function renderProgress() {
  const total = cards.length;
  const learned = cards.reduce((sum, card) => sum + Number(mastered.has(card.id)), 0);
  const selectedLearned = deck.reduce((sum, card) => sum + Number(mastered.has(card.id)), 0);
  ui.masteredCount.textContent = String(learned);
  ui.masteredTrack.style.width = `${total ? (learned / total) * 100 : 0}%`;
  ui.sessionMastered.textContent = String(selectedLearned);
}

function renderCard() {
  const card = currentCard();
  const isAllWeeks = selectedWeek === "all";
  const atStart = currentIndex === 0;
  const atEnd = currentIndex >= deck.length - 1;

  ui.deckEyebrow.textContent = isAllWeeks ? "ALL PRACTICES · MIXED DECK" : `WEEK ${selectedWeek} · PRACTICE DECK`;
  ui.deckTitle.textContent = isAllWeeks ? "Make it stick." : `Week ${selectedWeek}.`;
  ui.deckDescription.textContent = isAllWeeks
    ? "Recall the idea. Reveal the answer. Keep what you know."
    : `A focused run through ${deck.length} practice ${deck.length === 1 ? "file" : "files"}.`;
  ui.currentNumber.textContent = String(currentIndex + 1).padStart(2, "0");
  ui.deckCount.textContent = String(deck.length).padStart(2, "0");
  ui.progress.setAttribute("aria-valuemax", String(deck.length));
  ui.progress.setAttribute("aria-valuenow", String(currentIndex + 1));
  ui.sessionTrack.style.width = `${deck.length ? ((currentIndex + 1) / deck.length) * 100 : 0}%`;
  ui.cardTitle.textContent = card.title;
  ui.cardQuestion.textContent = card.question;
  ui.cardWeek.textContent = `WEEK ${card.week}`;
  ui.cardSource.textContent = card.practice;
  renderAnswer(card.answer);
  ui.cardSideLabel.textContent = isRevealed ? "ANSWER" : "QUESTION";
  ui.cardQuestion.hidden = isRevealed;
  ui.answer.hidden = !isRevealed;
  ui.flashcard.classList.toggle("is-answer", isRevealed);
  ui.flipHint.textContent = isRevealed
    ? (mastered.has(card.id) ? "You marked this one as known" : "Ready when you are")
    : "Think it through, then reveal";
  ui.reveal.hidden = isRevealed;
  ui.controls.hidden = isRevealed;
  ui.ratingRow.hidden = !isRevealed;
  ui.previous.disabled = atStart;
  ui.next.disabled = atEnd;
  renderProgress();
}

function moveCard(offset) {
  const target = currentIndex + offset;
  if (target < 0 || target >= deck.length) return;
  currentIndex = target;
  isRevealed = false;
  renderCard();
}

function rateCard(isKnown) {
  const card = currentCard();
  if (isKnown) mastered.add(card.id);
  else mastered.delete(card.id);
  saveProgress();

  if (currentIndex < deck.length - 1) {
    currentIndex += 1;
    isRevealed = false;
    renderCard();
  } else {
    renderCard();
    showToast(isKnown ? "Deck complete. Nice work." : "End of deck. Keep this one in your next review.");
  }
}

function shuffleDeck() {
  for (let index = deck.length - 1; index > 0; index -= 1) {
    const swapIndex = Math.floor(Math.random() * (index + 1));
    [deck[index], deck[swapIndex]] = [deck[swapIndex], deck[index]];
  }
  currentIndex = 0;
  isRevealed = false;
  renderCard();
  showToast("Deck shuffled.");
}

ui.previous.addEventListener("click", () => moveCard(-1));
ui.next.addEventListener("click", () => moveCard(1));
ui.reveal.addEventListener("click", () => {
  isRevealed = true;
  renderCard();
});
ui.again.addEventListener("click", () => rateCard(false));
ui.got.addEventListener("click", () => rateCard(true));
document.querySelector("#shuffle-button").addEventListener("click", shuffleDeck);
document.querySelector("#reset-progress").addEventListener("click", () => {
  if (!mastered.size || !window.confirm("Clear your saved progress for all practice cards?")) return;
  mastered.clear();
  saveProgress();
  renderCard();
  showToast("Saved progress cleared.");
});
document.querySelector("#help-button").addEventListener("click", () => ui.helpDialog.showModal());
document.querySelector("#close-help").addEventListener("click", () => ui.helpDialog.close());
ui.helpDialog.addEventListener("click", (event) => {
  if (event.target === ui.helpDialog) ui.helpDialog.close();
});

document.addEventListener("keydown", (event) => {
  if (ui.helpDialog.open || event.altKey || event.ctrlKey || event.metaKey) return;
  const target = event.target;
  const isTyping = target instanceof HTMLElement && (
    target.isContentEditable || ["INPUT", "TEXTAREA", "SELECT"].includes(target.tagName)
  );
  if (isTyping) return;

  if (event.key === "ArrowLeft") {
    event.preventDefault();
    moveCard(-1);
  } else if (event.key === "ArrowRight") {
    event.preventDefault();
    moveCard(1);
  } else if (event.code === "Space") {
    event.preventDefault();
    if (!isRevealed) {
      isRevealed = true;
      renderCard();
    }
  } else if (isRevealed && event.key === "1") {
    rateCard(false);
  } else if (isRevealed && event.key === "2") {
    rateCard(true);
  }
});

fetch("flashcards.json")
  .then((response) => {
    if (!response.ok) throw new Error(`Could not load flashcards (${response.status}).`);
    return response.json();
  })
  .then((data) => {
    if (!Array.isArray(data) || data.length === 0) throw new Error("The flashcard list is empty.");
    cards = data;
    deck = [...cards];
    document.querySelector("#detail-card-count").textContent = String(cards.length);
    makeWeekNavigation();
    renderCard();
  })
  .catch((error) => {
    ui.cardTitle.textContent = "The deck could not be loaded.";
    ui.cardQuestion.textContent = `${error.message} Open this page from a web server, then check that flashcards.json is beside index.html.`;
    ui.cardSource.textContent = "FLASHCARDS.JSON";
    ui.reveal.disabled = true;
    ui.previous.disabled = true;
    ui.next.disabled = true;
  });
