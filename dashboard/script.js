const portfolio = {
  repositoryUrl: "https://github.com/YOUR_USERNAME/YOUR_REPOSITORY",
  leetcodeUrl: "https://leetcode.com/YOUR_USERNAME/",
  problems: [
    { number: 1, name: "Two Sum", topic: "Arrays & Strings", difficulty: "Easy", code: "../arrays-strings/two_sum.py", notes: "../arrays-strings/two_sum.md" },
    { number: 344, name: "Reverse String", topic: "Arrays & Strings", difficulty: "Easy", code: "../arrays-strings/reverse_string.py", notes: "../arrays-strings/reverse_string.md" },
    { number: 242, name: "Valid Anagram", topic: "Arrays & Strings", difficulty: "Easy", code: "../arrays-strings/valid_anagram.py", notes: "../arrays-strings/valid_anagram.md" },
    { number: 121, name: "Best Time to Buy and Sell Stock", topic: "Arrays & Strings", difficulty: "Easy", code: "../arrays-strings/best_time_to_buy_and_sell_stock.py", notes: "../arrays-strings/best_time_to_buy_and_sell_stock.md" },
    { number: 14, name: "Longest Common Prefix", topic: "Arrays & Strings", difficulty: "Easy", code: "../arrays-strings/longest_common_prefix.py", notes: "../arrays-strings/longest_common_prefix.md" },
    { number: 704, name: "Binary Search", topic: "Basic Algorithms", difficulty: "Easy", code: "../basic-algorithms/binary_search.py", notes: "../basic-algorithms/binary_search.md" },
    { number: 283, name: "Move Zeroes", topic: "Basic Algorithms", difficulty: "Easy", code: "../basic-algorithms/move_zeroes.py", notes: "../basic-algorithms/move_zeroes.md" },
    { number: 20, name: "Valid Parentheses", topic: "Stacks", difficulty: "Easy", code: "../stacks/valid_parentheses.py", notes: "../stacks/valid_parentheses.md" },
    { number: 206, name: "Reverse Linked List", topic: "Linked Lists", difficulty: "Easy", code: "../linked-lists/reverse_linked_list.py", notes: "../linked-lists/reverse_linked_list.md", bonus: true }
  ]
};

const topicSymbols = {
  "Arrays & Strings": "[]",
  "Basic Algorithms": "⌁",
  Stacks: "▤",
  "Linked Lists": "↔"
};

document.getElementById("repo-link").href = portfolio.repositoryUrl;
document.getElementById("leetcode-link").href = portfolio.leetcodeUrl;

const topics = [...new Set(portfolio.problems.map((problem) => problem.topic))];
const topicProgress = document.getElementById("topic-progress");
const topicFilter = document.getElementById("topic-filter");
const problemList = document.getElementById("problem-list");

document.getElementById("implemented-count").textContent = portfolio.problems.length;
document.getElementById("easy-count").textContent = portfolio.problems.filter((problem) => problem.difficulty === "Easy").length;
document.getElementById("medium-count").textContent = portfolio.problems.filter((problem) => problem.difficulty === "Medium").length;
document.getElementById("accepted-count").textContent = "0";

topics.forEach((topic) => {
  const count = portfolio.problems.filter((problem) => problem.topic === topic).length;
  const row = document.createElement("article");
  row.className = "topic-row";
  row.innerHTML = `
    <div class="topic-row-head">
      <span class="topic-name"><span class="topic-symbol">${topicSymbols[topic]}</span>${topic}</span>
      <span class="topic-count">${count} / ${count} implemented</span>
    </div>
    <div class="topic-track" role="progressbar" aria-label="${topic} local implementations" aria-valuemin="0" aria-valuemax="${count}" aria-valuenow="${count}">
      <div class="topic-fill" style="width: 100%"></div>
    </div>`;
  topicProgress.append(row);

  const option = document.createElement("option");
  option.value = topic;
  option.textContent = topic;
  topicFilter.append(option);
});

function renderProblems(selectedTopic = "all") {
  const visibleProblems = portfolio.problems.filter((problem) => selectedTopic === "all" || problem.topic === selectedTopic);
  problemList.replaceChildren();

  if (visibleProblems.length === 0) {
    const row = document.createElement("tr");
    const cell = document.createElement("td");
    cell.colSpan = 5;
    cell.className = "empty-state";
    cell.textContent = "No problems in this topic yet.";
    row.append(cell);
    problemList.append(row);
    return;
  }

  visibleProblems.forEach((problem) => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td><span class="problem-number">${problem.number}</span><span class="problem-name">${problem.name}${problem.bonus ? " <span>(Bonus)</span>" : ""}</span></td>
      <td>${problem.topic}</td>
      <td><span class="difficulty">${problem.difficulty}</span></td>
      <td><span class="local-status">Implemented locally · not submitted</span></td>
      <td><a class="row-link" href="${problem.code}" aria-label="Open ${problem.name} solution" title="Open solution">↗</a></td>`;
    problemList.append(row);
  });
}

topicFilter.addEventListener("change", (event) => renderProblems(event.target.value));
renderProblems();
