function Pet({ pet, rewardMessage }) {
  if (!pet) return null;

  const getEmoji = (mood) => ({
    euforico: "🐱",
    feliz:    "😸",
    neutral:  "🐈",
    triste:   "😿",
  }[mood] || "🐱");

  const getBarColor = (level) => {
    if (level >= 70) return "#5aaa3a";
    if (level >= 40) return "#c8a020";
    return "#aa3a3a";
  };

  const getMoodLabel = (mood) => ({
    euforico: "EUFORICO!!",
    feliz:    "FELIZ :D",
    neutral:  "NEUTRAL :|",
    triste:   "TRISTE :(",
  }[mood] || mood.toUpperCase());

  return (
    <>
      {/* Sprite de la mascota */}
      <span className={`pet-sprite mood-${pet.mood}`}>
        {getEmoji(pet.mood)}
      </span>

      {/* Nombre */}
      <div className="pet-name-screen">{pet.name.toUpperCase()}</div>

      {/* Stats */}
      <div style={{ width: "100%", marginTop: "12px" }}>
        <div className="stats-row">
          <span className="stat-label">HP</span>
          <div className="stat-bar-bg">
            <div
              className="stat-bar-fill"
              style={{
                width: `${pet.happiness_level}%`,
                background: getBarColor(pet.happiness_level),
              }}
            />
          </div>
          <span className="stat-label" style={{ width: "auto", fontSize: "0.32rem", color: "#3a5a2a" }}>
            {pet.happiness_level}
          </span>
        </div>

        <div style={{ textAlign: "center", fontSize: "0.35rem", color: "#3a5a2a", marginTop: "6px" }}>
          {getMoodLabel(pet.mood)}
        </div>
      </div>

      {/* Mensaje de recompensa */}
      {rewardMessage && (
        <div className="reward-message">{rewardMessage}</div>
      )}
    </>
  );
}

export default Pet;