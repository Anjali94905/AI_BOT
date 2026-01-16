function sendMessage() {
  let input = document.getElementById("user-input");
  let message = input.value.trim();
  if (message === "") return;

  let chatBox = document.getElementById("chat-box");

  chatBox.innerHTML += `<p class="user"><b>You:</b> ${message}</p>`;

  let reply = getBotResponse(message);
  chatBox.innerHTML += `<p class="bot"><b>Bot:</b> ${reply}</p>`;

  input.value = "";
  chatBox.scrollTop = chatBox.scrollHeight;
}

function getBotResponse(input) {
  input = input.toLowerCase();

  if (input.includes("hello") || input.includes("hi")) {
    return "Hello! 😊 Are you looking for a job or career guidance?";
  } 
  else if (input.includes("job")) {
    return "As a fresher, focus on internships, entry-level roles, and skill-based jobs.";
  } 
  else if (input.includes("resume") || input.includes("cv")) {
    return "Keep your resume simple. Highlight skills, projects, and internships.";
  } 
  else if (input.includes("interview")) {
    return "Prepare basic technical questions, HR questions, and practice mock interviews.";
  } 
  else if (input.includes("skills")) {
    return "For freshers, skills like communication, basics of coding, and teamwork are very important.";
  } 
  else if (input.includes("experience")) {
    return "If you lack experience, mention academic projects, certifications, or internships.";
  } 
  else if (input.includes("salary")) {
    return "As a fresher, focus more on learning and growth rather than just salary.";
  } 
  else {
    return "I can help with jobs, resumes, interviews, and skills for freshers. Ask me 😊";
  }
}
