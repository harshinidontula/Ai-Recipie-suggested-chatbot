function sendMessage() {
    let msg = document.getElementById("userInput").value;

    if (msg.trim() === "") return;

    // Save message to Firebase
    db.collection("messages").add({
        sender: "user",
        text: msg,
        time: firebase.firestore.FieldValue.serverTimestamp()
    });

    // Clear input
    document.getElementById("userInput").value = "";
}

// Load messages in real-time
db.collection("messages")
  .orderBy("time")
  .onSnapshot(snapshot => {
      let chatBox = document.getElementById("chat-box");
      chatBox.innerHTML = "";

      snapshot.forEach(doc => {
          let msg = doc.data();
          let div = document.createElement("div");

          div.className = msg.sender === "user" ? "user-msg" : "bot-msg";
          div.innerText = msg.text;

          chatBox.appendChild(div);
      });

      chatBox.scrollTop = chatBox.scrollHeight;
  });
