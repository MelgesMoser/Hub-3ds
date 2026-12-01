import "./Navbar.css";
import { useState } from "react";
export default function Navbar({ darkMode, setDarkMode }) {
  const [menuOpen, setMenuOpen] = useState(false);
  return (
    <nav
      aria-label="Navegação principal"
      className={darkMode ? "navbar dark" : "navbar light"}
      onKeyDown={(event) => {
        if (event.key === "Escape") setMenuOpen(false);
      }}
    >
      <a className="logo" href="#inicio">
        3º DS
      </a>
      <ul id="main-menu" className={menuOpen ? "menu is-open" : "menu"}>
        <li>
          <a href="#turma" onClick={() => setMenuOpen(false)}>Turma</a>
        </li>
        <li>
          <a href="#materias" onClick={() => setMenuOpen(false)}>Matérias</a>
        </li>
        <li>
          <a href="#calendario" onClick={() => setMenuOpen(false)}>Calendário</a>
        </li>
        <li>
          <a href="#contato" onClick={() => setMenuOpen(false)}>Contato</a>
        </li>
      </ul>
      <div className="actions">
        <button
          type="button"
          className="toggle"
          aria-label={darkMode ? "Tema escuro ativo. Ativar tema claro" : "Tema claro ativo. Ativar tema escuro"}
          aria-pressed={darkMode}
          onClick={() => setDarkMode(!darkMode)}
        >
          <span className="theme-icon" aria-hidden="true">{darkMode ? "☾" : "☀"}</span>
        </button>
        <button
          type="button"
          className={menuOpen ? "menu-toggle is-open" : "menu-toggle"}
          aria-label={menuOpen ? "Fechar menu" : "Abrir menu"}
          aria-expanded={menuOpen}
          aria-controls="main-menu"
          onClick={() => setMenuOpen((open) => !open)}
        >
          <span />
          <span />
          <span />
        </button>
      </div>
    </nav>
  );
}
