import React, { useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [gameId, setGameId] = useState(null);
  const [word, setWord] = useState("");
  const [status, setStatus] = useState("");
  const [wrong, setWrong] = useState(0);
  const [remaining, setRemaining] = useState(0);
  const [usedLetters, setUsedLetters] = useState([]);

  /* KEYBOARD ROW STRUCTURE */
  const rows = [
    "ABCDEFG".split(""),
    "HIJKLMN".split(""),
    "OPQRSTU".split(""),
    "VWXYZ".split("")
  ];

  const startGame = async () => {
    const res = await fetch(`${API_URL}/game/new`, { method: "POST" });
    const data = await res.json();

    setGameId(data.game_id);
    setUsedLetters([]);

    fetchGameState(data.game_id);
  };

  const fetchGameState = async (id) => {
    const res = await fetch(`${API_URL}/game/${id}`);
    const data = await res.json();

    setWord(data.word);
    setStatus(data.status);
    setWrong(data.incorrect_guesses);
    setRemaining(data.remaining_guesses);
  };

  
  const guessLetter = async (letter) => {
  if (status !== "InProgress") return;

  const res = await fetch(`${API_URL}/game/${gameId}/guess`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ letter }),
  });

  const data = await res.json();

  // update used letters
  setUsedLetters([...usedLetters, letter]);

  // update UI directly from backend response
  setWord(data.word);
  setStatus(data.status);
  setWrong(data.incorrect_guesses);
  setRemaining(data.remaining_guesses);
  };

  return (
    <div className="app">
      <div className={`card ${status !== "InProgress" && gameId ? "disabled" : ""}`}>
        <h1>Word Guess Game</h1>

        {!gameId ? (
          <button className="start-btn" onClick={startGame}>
            Start Game
          </button>
        ) : (
          <>
            <h2 className="word">{word}</h2>

            <p>Status: {status}</p>
            <p>Wrong: {wrong}</p>
            <p>Remaining: {remaining}</p>

            {/* ROW-BASED KEYBOARD */}
            <div className="letters">
              {rows.map((row, i) => (
                <div key={i} className="row">
                  {row.map((l) => (
                    <button
                      key={l}
                      disabled={usedLetters.includes(l)}
                      onClick={() => guessLetter(l)}
                    >
                      {l}
                    </button>
                  ))}
                </div>
              ))}
            </div>

            <button className="new-btn" onClick={startGame}>
              New Game
            </button>
          </>
        )}
      </div>

      {/* WIN POPUP */}
      {status === "Won" && (
        <div className="overlay">
          <div className="popup">
            <h2>🎉 You Won!</h2>
            <p className="reveal">
              The word was: <strong>{word}</strong>
            </p>
            <button onClick={startGame}>Play Again</button>
          </div>
        </div>
      )}

      {/* LOSE POPUP */}
      {status === "Lost" && (
        <div className="overlay">
          <div className="popup">
            <h2>💀 You Lost!</h2>
            <p className="reveal">
              The word was: <strong>{word}</strong>
            </p>
            <button onClick={startGame}>Try Again</button>
          </div>
        </div>
      )}
    </div>
  );
}

export default App;