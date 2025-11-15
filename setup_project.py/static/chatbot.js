document.addEventListener('DOMContentLoaded', () => {
    const chatBox = document.getElementById('chatBox');
    const userInput = document.getElementById('userInput');
    const sendBtn = document.getElementById('sendBtn');

    // Your Spoonacular API Key
    const SPOONACULAR_API_KEY = "4878d76c50f54018b456b40eb0cef615"; // <-- Replace with your key

    // Append message to chat
    function appendMessage(sender, text) {
        const div = document.createElement('div');
        div.className = sender === 'user' ? 'user-msg' : 'bot-msg';
        div.textContent = text;
        chatBox.appendChild(div);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    // Fetch recipe from Spoonacular using user input as ingredients
    async function getRecipe(query) {
        try {
            // Convert user input into comma-separated ingredients
            const url = `https://api.spoonacular.com/recipes/complexSearch?query=${encodeURIComponent(query)}&number=1&addRecipeInformation=true&apiKey=${"4878d76c50f54018b456b40eb0cef615"}`;
            const res = await fetch(url);
            const data = await res.json();

            if (data.results && data.results.length > 0) {
                const recipe = data.results[0];
                const ingredientsList = recipe.extendedIngredients
                    .map(i => `- ${i.original}`)
                    .join("\n");
                const instructions = recipe.instructions 
                    ? recipe.instructions.replace(/<[^>]*>/g, "") 
                    : "No instructions available.";

                const message = `${recipe.title}\n\nIngredients:\n${ingredientsList}\n\nInstructions:\n${instructions}`;
                appendMessage('bot', message);
            } else {
                appendMessage('bot', "Sorry, I couldn't find any recipe for that.");
            }
        } catch (err) {
            console.error(err);
            appendMessage('bot', "Error fetching recipe. Try again later.");
        }
    }

    // Send message
    async function sendMessage() {
        const text = userInput.value.trim();
        if (!text) return;
        appendMessage('user', text);
        userInput.value = '';
        appendMessage('bot', "Searching recipe...");
        await getRecipe(text);
    }

    // Event listeners
    sendBtn.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', e => {
        if (e.key === 'Enter') sendMessage();
    });
});
