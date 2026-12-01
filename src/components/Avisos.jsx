import { motion } from "framer-motion";
import "./Avisos.css";

function localDateISO(date) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
}

export default function Avisos({ darkMode, events, connected }) {
  const today = new Date();
  const todayEvents = (events || []).filter((event) => event.event_date === localDateISO(today));
  const weekday = new Intl.DateTimeFormat("pt-BR", { weekday: "long" }).format(today);

  return (
    <motion.section
      className={darkMode ? "avisos dark" : "avisos light"}
      aria-label={`Avisos de hoje, ${weekday}`}
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.45, ease: "easeOut" }}
    >
      <div className="avisos-inner">
        <div className="avisos-label">
          <h2>Avisos do dia</h2>
          <span>HOJE · {weekday}</span>
        </div>
        <div className="avisos-content" aria-live="polite">
            {todayEvents.length ? todayEvents.map((event, index) => (
              <motion.article
                className="aviso-item"
                key={event.id}
                initial={{ opacity: 0, x: 12 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.35, delay: index * 0.07 }}
              >
                <span className="aviso-icon" aria-hidden="true">!</span>
                <div className="aviso-copy">
                  <strong>{event.title}</strong>
                  {event.description && <p>{event.description}</p>}
                </div>
                <span className="aviso-horario">
                  {event.time_start
                    ? `${event.time_start}${event.time_end ? ` – ${event.time_end}` : ""}`
                    : "Dia inteiro"}
                </span>
              </motion.article>
            )) : (
              <div className="avisos-empty" role="status">
                <p>{connected ? "Nenhum compromisso marcado para hoje." : "Conecte o Google Calendar para carregar os avisos de hoje."}</p>
              </div>
            )}
        </div>
      </div>
    </motion.section>
  );
}
