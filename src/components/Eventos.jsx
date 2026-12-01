import { motion } from "framer-motion";
import SectionHeading from "./SectionHeading";
import "./Eventos.css";

function getDateParts(value) {
  if (!value) return { day: "—", month: "", weekday: "", full: "Data não informada" };
  const date = new Date(`${value}T12:00:00`);
  return {
    day: new Intl.DateTimeFormat("pt-BR", { day: "2-digit" }).format(date),
    month: new Intl.DateTimeFormat("pt-BR", { month: "short" }).format(date).replace(".", "").toUpperCase(),
    weekday: new Intl.DateTimeFormat("pt-BR", { weekday: "short" }).format(date).replace(".", ""),
    full: new Intl.DateTimeFormat("pt-BR", { weekday: "long", day: "2-digit", month: "long", year: "numeric" }).format(date),
  };
}

function formatTime(event) {
  if (!event.time_start) return "Dia inteiro";
  return event.time_end ? `${event.time_start} – ${event.time_end}` : event.time_start;
}

export default function Eventos({ darkMode, events, connected }) {
  const now = new Date();
  const today = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, "0")}-${String(now.getDate()).padStart(2, "0")}`;
  const upcomingEvents = (events || [])
    .filter((event) => event.event_date && (
      event.event_date > today ||
      (event.event_date === today && (!event.time_end || event.time_end >= now.toTimeString().slice(0, 5)))
    ))
    .sort((a, b) => {
      const dateOrder = a.event_date.localeCompare(b.event_date);
      return dateOrder || (a.time_start || "").localeCompare(b.time_start || "");
    })
    .slice(0, 3);

  return (
    <motion.section
      className={darkMode ? "eventos dark" : "eventos light"}
      initial={{ opacity: 0, y: 24 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, amount: 0.15 }}
      transition={{ duration: 0.55, ease: [0.22, 1, 0.36, 1] }}
    >
      <SectionHeading kicker="Agenda da turma" title="Próximos eventos" description="Datas importantes, em ordem de chegada." />

      {upcomingEvents.length ? (
        <div className="eventos-grid">
          {upcomingEvents.map((event, index) => {
            const date = getDateParts(event.event_date);
            return (
              <motion.article
                key={event.id}
                className="evento-card"
                initial={{ opacity: 0, y: 18 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, amount: 0.2 }}
                transition={{ duration: 0.45, delay: index * 0.08, ease: "easeOut" }}
                whileHover={{ y: -5 }}
              >
                <div className="evento-topo">
                  <time className="evento-data" dateTime={event.event_date} aria-label={date.full}>
                    <span>{date.month}</span>
                    <strong>{date.day}</strong>
                    <span>{date.weekday}</span>
                  </time>
                  <div className="evento-resumo">
                    <span className="evento-categoria">{event.type || "Evento"}</span>
                    <h3 className="evento-titulo">{event.title}</h3>
                  </div>
                </div>

                <p className="evento-descricao">
                  {event.description || "Sem descrição informada na agenda."}
                </p>

                <div className="evento-rodape">
                  <span className="evento-horario-icon" aria-hidden="true">◷</span>
                  <span>{formatTime(event)}</span>
                </div>
              </motion.article>
            );
          })}
        </div>
      ) : (
        <motion.div
          className="eventos-vazio"
          role="status"
          initial={{ opacity: 0, scale: 0.98 }}
          whileInView={{ opacity: 1, scale: 1 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.4 }}
        >
          <span className="eventos-vazio-icone" aria-hidden="true">{connected ? "✓" : "↗"}</span>
          <div>
            <span className="eventos-vazio-etiqueta">PRÓXIMAS DATAS</span>
            <h3>{connected ? "Nenhum evento futuro" : "Sua agenda, por aqui"}</h3>
            <p>{connected
              ? "Os próximos compromissos do Google Calendar aparecem aqui assim que forem marcados."
              : "Conecte o Google Calendar para ver os próximos eventos da agenda."}</p>
          </div>
          {!connected && <a className="eventos-vazio-link" href="#calendario">Conectar agenda <span aria-hidden="true">→</span></a>}
        </motion.div>
      )}
    </motion.section>
  );
}
