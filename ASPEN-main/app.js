const btn = document.querySelector('.talk');
const content = document.querySelector('.content');

// Gemini API Configuration
// IMPORTANT: Replace 'YOUR_GEMINI_API_KEY' with your actual Gemini API key from Google AI Studio
// Get your free API key at: https://makersuite.google.com/app/apikey
const GEMINI_API_KEY = 'AIzaSyAtrbVhSVPtDSGudybYVmvEeRRKT_d9814'; // Replace with your actual Gemini API key
const GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-live-001:generateContent';

function speak(sentence) {
    const text_speak = new SpeechSynthesisUtterance(sentence);

    text_speak.rate = 1;
    text_speak.pitch = 1;

    window.speechSynthesis.speak(text_speak);
}  
  

function wishMe() {
    var day = new Date();
    var hr = day.getHours();

    if(hr >= 0 && hr < 12) {
        speak("Good Morning");
    }

    else if(hr == 12) {
        speak("Good noon ");
    }

    else if(hr > 12 && hr <= 16) {
        speak("Good Afternoon ");
    }

    else {
        speak("Good Evening");
    }
}

function getWeather(city) {
    const apiKey = '2dbc88bda6faefa5fb5a0b986af22e57'; 
    const apiUrl = `https://api.openweathermap.org/data/2.5/weather?q=${city}&appid=${apiKey}&units=metric`;

    fetch(apiUrl)
    .then(response => response.json())
    .then(data => {
        if (data.cod === "404") {
            const finalText = "Sorry, I could not find weather information for that city.";
            speak(finalText);
        } else {
            const weatherDescription = data.weather[0].description;
            const temperature = data.main.temp;
            const finalText = `The weather in ${city} is currently ${weatherDescription} with a temperature of ${temperature} degrees Celsius.`;
            speak(finalText);
        }
    })
    .catch(error => {
        console.error('Error fetching weather:', error);
    });
}

function getJoke() {
    const apiUrl = 'https://official-joke-api.appspot.com/random_joke';

    fetch(apiUrl)
    .then(response => response.json())
    .then(data => {
        const setup = data.setup;
        const punchline = data.punchline;
        const finalText = `Here's a joke: ${setup}... ${punchline}`;
        speak(finalText);
    })
    .catch(error => {
        console.error('Error fetching joke:', error);
    });
}

function getRandomQuote() {
    const apiUrl = 'https://api.quotable.io/random';

    fetch(apiUrl)
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error: ${response.status} - ${response.statusText}`);
        }
        return response.json();
    })
    .then(data => {
        const quote = data.content;
        const author = data.author;
        const finalText =`Here's the quote: ,"${quote}" `; //- ${author}
        speak(finalText);
    })
    .catch(error => {
        console.error('Error fetching quote:', error);
    });
}

function getRandomImage() {
    const apiUrl = 'https://api.unsplash.com/photos/random';
    const accessKey = '-utmIIuT63pRvo4TNpV3Ai2qAhK3wwtw20AM9cEK19c'; // Replace with your Unsplash access key

    fetch(apiUrl, {
        headers: {
            'Authorization': `Client-ID ${accessKey}`
        }
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error: ${response.status} - ${response.statusText}`);
        }
        return response.json();
    })
    .then(data => {
        const imageUrl = data.urls.regular;
        const finalText = "Here is the random image";
        speak(finalText);
        window.open(imageUrl, '_blank'); // Open the image URL in a new tab
    })
    .catch(error => {
        console.error('Error fetching random image:', error);
    });
}

function getWikipediaSummary(topic) {
    const apiUrl = `https://en.wikipedia.org/api/rest_v1/page/summary/${topic}`;

    fetch(apiUrl)
    .then(response => response.json())
    .then(data => {
        const summary = data.extract;
        const finalText = `According to Wikipedia, ${summary}`;
        speak(finalText);
    })
    .catch(error => {
        console.error('Error fetching Wikipedia summary:', error);
    });
}

function getRandomTriviaQuestion() {
    const apiUrl = 'https://opentdb.com/api.php?amount=1';

    fetch(apiUrl)
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error: ${response.status} - ${response.statusText}`);
        }
        return response.json();
    })
    .then(data => {
        const question = data.results[0].question;
        const correctAnswer = data.results[0].correct_answer;
        const finalText = `Here's a random trivia question: ${question}. The correct answer is ${correctAnswer}`;
        speak(finalText);
    })
    .catch(error => {
        console.error('Error fetching random trivia question:', error);
    });
}

function getRandomRecipe() {
    const apiUrl = 'https://www.themealdb.com/api/json/v1/1/random.php';

    fetch(apiUrl)
    .then(response => {
        if (!response.ok) {
            throw new Error(`Error: ${response.status} - ${response.statusText}`);
        }
        return response.json();
    })
    .then(data => {
        const recipe = data.meals[0];
        const recipeName = recipe.strMeal;
        const youtube_link = recipe.strYoutube;
        const finalText = `Here's a random recipe: ${recipeName}. The YouTube link for the recipe is opening.`;

        speak(finalText);

        // Wait for 5 seconds (5000 milliseconds)
        setTimeout(() => {
            // Open YouTube link in a new window after delay
            window.open(youtube_link, '_blank');
        }, 10000);
    })
    .catch(error => {
        console.error('Error fetching random recipe:', error);
    });
}

// Check if Gemini API key is configured
function isGeminiConfigured() {
    return GEMINI_API_KEY && GEMINI_API_KEY !== 'YOUR_GEMINI_API_KEY';
}

// Gemini AI Integration
async function getGeminiResponse(userMessage) {
    // Check if API key is configured
    if (!isGeminiConfigured()) {
        speak("Please configure your Gemini API key to enable AI responses.");
        return;
    }

    try {
        const response = await fetch(`${GEMINI_API_URL}?key=${GEMINI_API_KEY}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                contents: [{
                    parts: [{
                        text: `You are Aspen, a helpful virtual assistant. Respond conversationally and helpfully to: "${userMessage}". Keep responses concise (1-2 sentences) since this will be spoken aloud.`
                    }]
                }],
                generationConfig: {
                    temperature: 0.7,
                    topK: 40,
                    topP: 0.95,
                    maxOutputTokens: 150,
                }
            })
        });

        if (!response.ok) {
            if (response.status === 401) {
                throw new Error('Invalid API key. Please check your Gemini API key.');
            } else if (response.status === 429) {
                throw new Error('Rate limit exceeded. Please try again later.');
            } else {
                throw new Error(`Gemini API error: ${response.status} - ${response.statusText}`);
            }
        }

        const data = await response.json();
        
        if (data.candidates && data.candidates.length > 0 && data.candidates[0].content) {
            const aiResponse = data.candidates[0].content.parts[0].text;
            speak(aiResponse);
        } else {
            throw new Error('Invalid response format from Gemini API');
        }
        
    } catch (error) {
        console.error('Error calling Gemini API:', error);
        
        // Provide specific error messages based on the error type
        if (error.message.includes('Invalid API key')) {
            speak("Your Gemini API key seems to be invalid. Please check your configuration.");
        } else if (error.message.includes('Rate limit')) {
            speak("I'm getting too many requests right now. Please try again in a moment.");
        } else if (error.message.includes('fetch')) {
            speak("I'm having trouble connecting to the internet. Please check your connection.");
        } else {
            speak("I'm having trouble processing your request right now. Please try again later.");
        }
    }
}


window.addEventListener('load', ()=>{
    speak("Activating Aspen");
    speak("Going online");
    wishMe();
})

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const recognition = new SpeechRecognition();

recognition.onresult = (event) => {
    const current = event.resultIndex;
    const transcript = event.results[current][0].transcript;
    content.textContent = transcript;
    speakThis(transcript.toLowerCase());
}

btn.addEventListener('click', ()=>{
    recognition.start();
})

async function speakThis(message) {
    const speech = new SpeechSynthesisUtterance();
    let useGemini = false;

    // Check for specific action commands first (these will NOT use Gemini)
    if(message.includes('climate')) {
        const city = message.split("climate")[1].replace(".", "").trim();
        getWeather(city);
        return; // Exit early, getWeather handles the speaking
    }

    else if(message.includes('joke')) {
        getJoke();
        return; // Exit early, getJoke handles the speaking
    }

    else if(message.includes('random image')) {
        getRandomImage();
        return; // Exit early, getRandomImage handles the speaking
    }

    else if(message.includes('quote')) {
        getRandomQuote();
        return; // Exit early, getRandomQuote handles the speaking
    }

    else if(message.includes('summary')) {
        const topic = message.split("summary")[1].replace(".","").replace("of","").trim();
        getWikipediaSummary(topic);
        return; // Exit early, getWikipediaSummary handles the speaking
    }

    else if(message.includes('question')) {
        getRandomTriviaQuestion();
        return; // Exit early, getRandomTriviaQuestion handles the speaking
    }

    else if(message.includes('recipe')) {
        getRandomRecipe();
        return; // Exit early, getRandomRecipe handles the speaking
    }

    else if(message.includes('open youtube')) {
        window.open("https://www.youtube.com/", "_blank");
        const finalText = "Opening youtube";
        speech.text = finalText;
    }

    else if(message.includes('find on youtube')) {
        window.open(`https://www.youtube.com/search?q=${message.replace("find on youtube ", "").replace("about ","").replace("?","").replace(".","").replace("regarding ","")}`, "_blank");
        const finalText = "This is what i found on youtube regarding "+message.replace("find on youtube ", "").replace("about ","").replace("?","").replace(".","").replace("regarding ","") ;
        speech.text = finalText;
    }

    else if(message.includes('open google')) {
        window.open("https://google.com", "_blank");
        const finalText = "Opening Google";
        speech.text = finalText;
    }

    else if(message.includes('open instagram')) {
        window.open("https://instagram.com", "_blank");
        const finalText = "Opening instagram";
        speech.text = finalText;
    }
    
    else if(message.includes('time right now')) {
        const time = new Date().toLocaleString(undefined, {hour: "numeric", minute: "numeric"})
        const finalText = `The current time is ${time}`;
        speech.text = finalText;
    }
    
    else if(message.includes('date')) {
        const date = new Date().toLocaleString(undefined, {month: "short", day: "numeric", year: "numeric"})
        const finalText = `Today's date is ${date}`;
        speech.text = finalText;
    }

    else if(message.includes('what is') || message.includes('who is') || message.includes('what are')) {
        window.open(`https://www.google.com/search?q=${message.replace("what is", "+").replace("who is","").replace("?","").replace("what are ","")}`, "_blank");
        const finalText = "This is what i found on internet regarding " + message.replace("what is","").replace("who is","").replace("?","").replace("what are ","");
        speech.text = finalText;
    }

    else if(message.includes('wikipedia')) {
        window.open(`https://en.wikipedia.org/wiki/${message.replace("wikipedia","").replace(",","").replace(".","").replace("search on","").replace("regarding ","").replace("about ","")}`, "_blank");
        const finalText = "This is what i found on wikipedia regarding " + message.replace("wikipedia","").replace(",","").replace(".","").replace("search on","").replace("regarding ","").replace("about ","");
        speech.text = finalText;
    }

    else if(message.includes('where is') || message.includes('on map')) {
        window.open(`https://www.google.co.in/maps/search/${message.replace("where is", "").replace("?","").replace("on map","").replace(".","")}`, "_blank");
        const finalText = "This is what i found on google maps regarding" + message.replace("where is","").replace("on map","");
        speech.text = finalText;
    }

    else if(message.includes('open calculator')) {
        window.open('Calculator:///')
        const finalText = "Opening Calculator";
        speech.text = finalText;
    }

    else if(message.includes('bye') || message.includes('exit')) {
        const finalText = "Goodbye, see you soon";
        speech.text = finalText;
    }

    // Use Gemini for conversational responses and unknown commands
    else {
        useGemini = true;
    }

    // If it's not a specific action, use Gemini AI for intelligent responses
    if (useGemini) {
        await getGeminiResponse(message);
        return; // Exit early, getGeminiResponse handles the speaking
    }

    // Speak the response for specific actions that set speech.text
    if (speech.text && speech.text !== "") {
        speech.volume = 1;
        speech.pitch = 1;
        speech.rate = 1;
        window.speechSynthesis.speak(speech);
    }
}