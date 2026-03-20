const API = "http://127.0.0.1:8000/api";
const AUDIO = "http://127.0.0.1:8000/audio";

let mediaRecorder;
let audioChunks = [];
let isPlaying = false;


// START CALL
document.getElementById("startBtn").onclick = async () => {

    document.getElementById("status").innerText = "Starting call...";

    const res = await fetch(API + "/start-call", { method: "POST" });
    const data = await res.json();

    await playAudio(data.audio);

    setTimeout(startRecording, 1500);
};


// RECORD
async function startRecording() {

    if (isPlaying) return;

    document.getElementById("status").innerText = "Listening...";

    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });

    mediaRecorder = new MediaRecorder(stream);
    audioChunks = [];

    mediaRecorder.start();

    mediaRecorder.ondataavailable = e => {
        audioChunks.push(e.data);
    };

    setTimeout(stopRecording, 4000);
}


// STOP RECORD
async function stopRecording() {

    mediaRecorder.stop();

    mediaRecorder.onstop = async () => {

        const blob = new Blob(audioChunks, { type: "audio/wav" });

        const formData = new FormData();
        formData.append("file", blob, "voice.wav");

        const res = await fetch(API + "/voice-input", {
            method: "POST",
            body: formData
        });

        const data = await res.json();
        const transcript = data.transcript;

        console.log("User said:", transcript);

        if (!transcript || transcript.length < 2) {
            setTimeout(startRecording, 1500);
            return;
        }

        const aiRes = await fetch(API + "/conversation", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: transcript })
        });

        const aiData = await aiRes.json();

        if (aiData.audio) {
            await playAudio(aiData.audio);
        }

        setTimeout(startRecording, 1500);
    };
}


// 🔥 FINAL AUDIO PLAYER (ULTRA STABLE)
async function playAudio(filename) {

    return new Promise(async (resolve) => {

        if (!filename) {
            resolve();
            return;
        }

        const url = AUDIO + "/" + filename + "?t=" + Date.now();

        isPlaying = true;

        try {

            // 🔥 fetch + blob approach (most reliable)
            const response = await fetch(url);
            const blob = await response.blob();

            const audioUrl = URL.createObjectURL(blob);

            const audio = new Audio(audioUrl);

            audio.onended = () => {
                isPlaying = false;
                resolve();
            };

            audio.onerror = () => {
                console.log("Audio error");
                isPlaying = false;
                resolve();
            };

            await audio.play();

        } catch (err) {
            console.log("Play failed:", err);
            isPlaying = false;
            resolve();
        }

    });
}