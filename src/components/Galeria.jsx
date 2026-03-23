import "./Galeria.css";

import img1 from "../assets/apresentacoes.png";
import img2 from "../assets/3ds.png";
import img3 from "../assets/2k26.png";
import img4 from "../assets/trotes.png";

function Galeria({ darkMode }) {
  return (
    <div className={`galeria ${darkMode ? "dark" : "light"}`}>
      <h2 className="galeria-title">GALERIA</h2>

      <div className="galeria-grid">
        <div className={`galeria-card card-1 ${darkMode ? "dark" : "light"}`}>
          <img src={img1} alt="Apresentações" />
          <div className="overlay">
            <span>APRESENTAÇÕES</span>
          </div>
        </div>

        <div className={`galeria-card card-2 ${darkMode ? "dark" : "light"}`}>
          <img src={img2} alt="3DS" />
          <div className="overlay">
            <span>3°DS</span>
          </div>
        </div>

        <div className={`galeria-card card-3 ${darkMode ? "dark" : "light"}`}>
          <img src={img3} alt="2K26" />
          <div className="overlay">
            <span>2K26</span>
          </div>
        </div>

        <div className={`galeria-card card-4 ${darkMode ? "dark" : "light"}`}>
          <img src={img4} alt="Trotes" />
          <div className="overlay">
            <span>TROTES</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Galeria;