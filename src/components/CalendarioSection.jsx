import { useCallback, useEffect, useState } from "react";
import SectionHeading from "./SectionHeading";
import "./CalendarioSection.css";
const GOOGLE_CLIENT_ID = import.meta.env.VITE_GOOGLE_CLIENT_ID;
const GOOGLE_API = "https://www.googleapis.com/calendar/v3";
const GOOGLE_TOKEN_STORAGE_KEY = "3ds-google-calendar-access";
const MONTHS_PT = [
  "Janeiro",
  "Fevereiro",
  "Março",
  "Abril",
  "Maio",
  "Junho",
  "Julho",
  "Agosto",
  "Setembro",
  "Outubro",
  "Novembro",
  "Dezembro",
];
const DAYS_PT = ["Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"];
const EVENT_TYPES = [
  "Trabalho",
  "Prova",
  "Tarefa",
  "Reunião",
  "Evento",
  "Outro",
];
function toISO(date) {
  return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, "0")}-${String(date.getDate()).padStart(2, "0")}`;
}

function loadSavedGoogleToken() {
  try {
    const saved = JSON.parse(sessionStorage.getItem(GOOGLE_TOKEN_STORAGE_KEY) || "null");
    if (saved?.accessToken && saved.expiresAt > Date.now() + 30_000) return saved.accessToken;
    sessionStorage.removeItem(GOOGLE_TOKEN_STORAGE_KEY);
  } catch {
    return "";
  }
  return "";
}

function clearSavedGoogleToken() {
  try {
    sessionStorage.removeItem(GOOGLE_TOKEN_STORAGE_KEY);
  } catch {
    // A sessão em memória ainda pode continuar ativa.
  }
}

function formatCalendarEvent(item) {
  const start = item.start?.dateTime || item.start?.date;
  const end = item.end?.dateTime || item.end?.date;
  const localDate = (value) => {
    if (!value) return "";
    if (/^\d{4}-\d{2}-\d{2}$/.test(value)) return value;
    return toISO(new Date(value));
  };
  const localTime = (value) => value
    ? new Date(value).toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" })
    : "";
  const privateData = item.extendedProperties?.private || {};
  return {
    id: item.id,
    title: item.summary || "Sem título",
    description: item.description || "",
    event_date: localDate(start),
    time_start: item.start?.dateTime ? localTime(item.start.dateTime) : "",
    time_end: item.end?.dateTime ? localTime(item.end.dateTime) : "",
    type: privateData.threeDsType || "Evento",
    creator_name: privateData.threeDsCreator || "",
    responsible_names: privateData.threeDsResponsible || "",
    src: "google",
  };
}

export default function CalendarioSection({ darkMode, onUpcomingEventsChange, onTodayEventsChange }) {
  const today = new Date();
  const [visibleMonth, setVisibleMonth] = useState(
    () => new Date(today.getFullYear(), today.getMonth(), 1),
  );
  const year = visibleMonth.getFullYear();
  const month = visibleMonth.getMonth();
  const [googleToken, setGoogleToken] = useState(loadSavedGoogleToken);
  const [calendarStatus, setCalendarStatus] = useState("");
  const [loadingEvents, setLoadingEvents] = useState(false);
  const [leftOpen, setLeftOpen] = useState(false);
  const [creatorName, setCreatorName] = useState("");
  const [responsibleNames, setResponsibleNames] = useState("");
  const [form, setForm] = useState({
    title: "",
    description: "",
    eventDate: "",
    timeStart: "",
    timeEnd: "",
    type: "Trabalho",
  });
  const [saving, setSaving] = useState(false);
  const [events, setEvents] = useState([]);
  const [hoveredEventId, setHoveredEventId] = useState(null);
  const [eventToDelete, setEventToDelete] = useState(null);
  const [isDeleting, setIsDeleting] = useState(false);

  const requestGoogleAccess = () => {
    if (!GOOGLE_CLIENT_ID) {
      setCalendarStatus("Configure VITE_GOOGLE_CLIENT_ID para conectar.");
      return;
    }
    if (!window.google?.accounts?.oauth2) {
      setCalendarStatus("Não foi possível carregar o acesso do Google. Atualize a página.");
      return;
    }
    const tokenClient = window.google.accounts.oauth2.initTokenClient({
      client_id: GOOGLE_CLIENT_ID,
      scope: "https://www.googleapis.com/auth/calendar.events.owned",
      callback: (response) => {
        if (response.error) {
          setCalendarStatus("A conexão com o Google Calendar não foi autorizada.");
          return;
        }
        setGoogleToken(response.access_token);
        try {
          sessionStorage.setItem(GOOGLE_TOKEN_STORAGE_KEY, JSON.stringify({
            accessToken: response.access_token,
            expiresAt: Date.now() + Number(response.expires_in || 3600) * 1000,
          }));
        } catch {
          // A conexão em memória continua funcionando se o armazenamento da sessão estiver indisponível.
        }
        setCalendarStatus("Conta Google autorizada. Verificando acesso ao Calendar…");
      },
    });
    tokenClient.requestAccessToken();
  };

  const googleRequest = useCallback(async (path, options = {}) => {
    const response = await fetch(`${GOOGLE_API}${path}`, {
      ...options,
      headers: {
        Authorization: `Bearer ${googleToken}`,
        ...(options.body ? { "Content-Type": "application/json" } : {}),
        ...options.headers,
      },
    });
    if (!response.ok) {
      if (response.status === 401) {
        setGoogleToken("");
        clearSavedGoogleToken();
        onUpcomingEventsChange(null);
        onTodayEventsChange(null);
        setCalendarStatus("Sua autorização expirou. Conecte-se novamente.");
      }
      const detail = await response.json().catch(() => ({}));
      throw new Error(detail.error?.message || "Falha ao acessar o Google Calendar.");
    }
    return response.status === 204 ? null : response.json();
  }, [googleToken, onUpcomingEventsChange, onTodayEventsChange]);

  const refreshCalendarPanels = useCallback(async () => {
    if (!googleToken) {
      onUpcomingEventsChange(null);
      onTodayEventsChange(null);
      return;
    }
    try {
      const now = new Date();
      const todayStart = new Date(now.getFullYear(), now.getMonth(), now.getDate());
      const tomorrowStart = new Date(now.getFullYear(), now.getMonth(), now.getDate() + 1);
      const [upcomingData, todayData] = await Promise.all([
        googleRequest(
        `/calendars/primary/events?singleEvents=true&orderBy=startTime&timeMin=${encodeURIComponent(now.toISOString())}&maxResults=24`,
        ),
        googleRequest(
          `/calendars/primary/events?singleEvents=true&orderBy=startTime&timeMin=${encodeURIComponent(todayStart.toISOString())}&timeMax=${encodeURIComponent(tomorrowStart.toISOString())}&maxResults=100`,
        ),
      ]);
      onUpcomingEventsChange((upcomingData.items || []).map(formatCalendarEvent));
      onTodayEventsChange((todayData.items || []).map(formatCalendarEvent));
    } catch {
      onUpcomingEventsChange(null);
      onTodayEventsChange(null);
    }
  }, [googleRequest, googleToken, onUpcomingEventsChange, onTodayEventsChange]);

  useEffect(() => {
    refreshCalendarPanels();
  }, [refreshCalendarPanels]);

  useEffect(() => {
    if (!googleToken) return;
    let cancelled = false;
    const loadEvents = async () => {
      setLoadingEvents(true);
      try {
        const start = new Date(year, month, 1).toISOString();
        const end = new Date(year, month + 1, 1).toISOString();
        const data = await googleRequest(
          `/calendars/primary/events?singleEvents=true&orderBy=startTime&timeMin=${encodeURIComponent(start)}&timeMax=${encodeURIComponent(end)}&maxResults=250`,
        );
        if (cancelled) return;
        setEvents((data.items || []).map(formatCalendarEvent));
        setCalendarStatus("Google Calendar conectado.");
      } catch (error) {
        if (!cancelled) {
          setCalendarStatus(`A conta Google foi autorizada, mas o Calendar não respondeu: ${error.message}`);
        }
      } finally {
        if (!cancelled) setLoadingEvents(false);
      }
    };
    loadEvents();
    return () => { cancelled = true; };
  }, [googleRequest, googleToken, year, month]);

  /* =========================
     ADICIONAR EVENTO
  ========================= */

  const handleSubmit = async () => {
    if (!googleToken) {
      setCalendarStatus("Conecte sua conta Google antes de adicionar eventos.");
      return;
    }
    if (!form.title || !form.eventDate || !creatorName.trim()) {
      alert("Preencha o título, data e o seu nome.");
      return;
    }
    if (Boolean(form.timeStart) !== Boolean(form.timeEnd)) {
      alert("Preencha o horário de início e de término, ou deixe os dois vazios para um evento de dia inteiro.");
      return;
    }
    setSaving(true);
    try {
      const start = form.timeStart
        ? { dateTime: `${form.eventDate}T${form.timeStart}:00`, timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone }
        : { date: form.eventDate };
      const nextDay = new Date(`${form.eventDate}T12:00:00`);
      nextDay.setDate(nextDay.getDate() + 1);
      const endDate = form.timeEnd ? form.eventDate : toISO(nextDay);
      const end = form.timeEnd
        ? { dateTime: `${endDate}T${form.timeEnd}:00`, timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone }
        : { date: endDate };
      const created = await googleRequest("/calendars/primary/events", {
        method: "POST",
        body: JSON.stringify({
          summary: form.title,
          description: form.description,
          start,
          end,
          extendedProperties: { private: { threeDsType: form.type, threeDsCreator: creatorName, threeDsResponsible: responsibleNames } },
        }),
      });
      const createdStart = created.start?.dateTime || created.start?.date;
      setEvents((prev) => [...prev, {
        id: created.id, title: created.summary, description: created.description || "",
        event_date: createdStart ? createdStart.slice(0, 10) : "",
        time_start: created.start?.dateTime?.slice(11, 16) || "", type: form.type,
        creator_name: creatorName, responsible_names: responsibleNames, src: "google",
      }]);
      await refreshCalendarPanels();

      /* Limpar formulário */

      setForm({
        title: "",
        description: "",
        eventDate: "",
        timeStart: "",
        timeEnd: "",
        type: "Trabalho",
      });
      setCreatorName("");
      setResponsibleNames("");
      setLeftOpen(false);
      setCalendarStatus("Evento salvo no Google Calendar.");
    } catch (error) {
      console.error("Erro ao adicionar evento:", error);
      setCalendarStatus(error.message || "Não foi possível adicionar o evento.");
    } finally {
      setSaving(false);
    }
  };

  /* =========================
     EXCLUIR EVENTO
  ========================= */

  const handleDeleteConfirm = async () => {
    if (!eventToDelete) return;
    setIsDeleting(true);
    try {
      if (eventToDelete.src === "google") {
        await googleRequest(`/calendars/primary/events/${encodeURIComponent(eventToDelete.id)}`, { method: "DELETE" });
      }
      setEvents((prev) =>
        prev.filter((event) => event.id !== eventToDelete.id),
      );
      await refreshCalendarPanels();
      setEventToDelete(null);
      setCalendarStatus("Evento excluído do Google Calendar.");
    } catch (error) {
      setCalendarStatus(error.message || "Não foi possível excluir o evento.");
    } finally {
      setIsDeleting(false);
    }
  };

  /* =========================
     CALENDÁRIO
  ========================= */

  const firstDay = new Date(year, month, 1).getDay();
  const daysInMonth = new Date(year, month + 1, 0).getDate();
  const cells = [
    ...Array(firstDay).fill(null),
    ...Array.from(
      {
        length: daysInMonth,
      },
      (_, index) => index + 1,
    ),
  ];
  const monthPrefix = `${year}-${String(month + 1).padStart(2, "0")}`;
  const monthEvents = events
    .filter(
      (event) =>
        event.event_date && event.event_date.slice(0, 7) === monthPrefix,
    )
    .sort((a, b) => a.event_date.localeCompare(b.event_date));

  /* =========================
     TROCAR MÊS
  ========================= */

  const previousMonth = () => {
    setVisibleMonth((currentMonth) => {
      return new Date(currentMonth.getFullYear(), currentMonth.getMonth() - 1, 1);
    });
  };
  const nextMonth = () => {
    setVisibleMonth((currentMonth) => {
      return new Date(currentMonth.getFullYear(), currentMonth.getMonth() + 1, 1);
    });
  };
  return (
    <>
      <section
        id="calendario"
        className={
          darkMode ? "calendar-section dark" : "calendar-section light"
        }
      >
        <SectionHeading kicker="Organize a rotina" title="Calendário" description="Acompanhe os compromissos da turma em um só lugar." />
        <div className="calendar-inner">
          <div className="calendar-connection">
            <button type="button" className="calendar-connect-btn" onClick={requestGoogleAccess}>
              {googleToken ? "Conta Google autorizada" : "Conectar Google Calendar"}
            </button>
            {calendarStatus && <p className="calendar-status" role="status">{calendarStatus}</p>}
          </div>
          {/* =========================
              MENU LATERAL
           ========================= */}

          <div className="calendar-plus-container">
            <button
              type="button"
              onClick={() => setLeftOpen(!leftOpen)}
              className="calendar-plus-btn"
              title="Adicionar Evento"
            >
              {leftOpen ? "×" : "+"}
            </button>

            {leftOpen && (
              <div className="calendar-left-menu">
                <h4 className="calendar-form-title">Novo Evento</h4>

                <input
                  type="text"
                  placeholder="Seu nome *"
                  value={creatorName}
                  onChange={(e) => setCreatorName(e.target.value)}
                  className="calendar-input"
                />

                <input
                  type="text"
                  placeholder="Responsável (opcional)"
                  value={responsibleNames}
                  onChange={(e) => setResponsibleNames(e.target.value)}
                  className="calendar-input"
                />

                <input
                  type="text"
                  placeholder="Título *"
                  value={form.title}
                  onChange={(e) =>
                    setForm({
                      ...form,
                      title: e.target.value,
                    })
                  }
                  className="calendar-input"
                />

                <textarea
                  placeholder="Descrição"
                  value={form.description}
                  onChange={(e) =>
                    setForm({
                      ...form,
                      description: e.target.value,
                    })
                  }
                  className="calendar-input calendar-textarea"
                />

                <input
                  type="date"
                  value={form.eventDate}
                  onChange={(e) =>
                    setForm({
                      ...form,
                      eventDate: e.target.value,
                    })
                  }
                  className="calendar-input"
                />

                <div className="time-container">
                  <input
                    type="time"
                    value={form.timeStart}
                    onChange={(e) =>
                      setForm({
                        ...form,
                        timeStart: e.target.value,
                      })
                    }
                    className="calendar-input"
                  />

                  <input
                    type="time"
                    value={form.timeEnd}
                    onChange={(e) =>
                      setForm({
                        ...form,
                        timeEnd: e.target.value,
                      })
                    }
                    className="calendar-input"
                  />
                </div>

                <select
                  value={form.type}
                  onChange={(e) =>
                    setForm({
                      ...form,
                      type: e.target.value,
                    })
                  }
                  className="calendar-input"
                >
                  {EVENT_TYPES.map((type) => (
                    <option key={type} value={type}>
                      {type}
                    </option>
                  ))}
                </select>

                <button
                  type="button"
                  onClick={handleSubmit}
                  disabled={saving}
                  className="submit-event-btn"
                >
                  {saving ? "Salvando..." : "Adicionar Evento"}
                </button>
              </div>
            )}
          </div>

          {/* =========================
              CALENDÁRIO
           ========================= */}

          <div className="calendar-box">
            <div className="calendar-header">
              <button
                type="button"
                className="calendar-nav-btn"
                onClick={previousMonth}
                aria-label="Mês anterior"
              >
                ‹
              </button>

              <span className="calendar-month-title">
                {MONTHS_PT[month]} {year}
              </span>

              <button
                type="button"
                className="calendar-nav-btn"
                onClick={nextMonth}
                aria-label="Próximo mês"
              >
                ›
              </button>
            </div>

            <div className="calendar-grid">
              {DAYS_PT.map((day) => (
                <div key={day} className="calendar-day-head">
                  {day}
                </div>
              ))}

              {cells.map((day, index) => {
                if (!day) {
                  return (
                    <div key={`empty-${index}`} className="calendar-empty" />
                  );
                }
                const iso = `${year}-${String(month + 1).padStart(2, "0")}-${String(day).padStart(2, "0")}`;
                const hasEvent = monthEvents.some(
                  (event) => event.event_date?.slice(0, 10) === iso,
                );
                const isToday = iso === toISO(today);
                let cellClass = "calendar-day-cell";
                if (hasEvent) {
                  cellClass += " has-event";
                }
                if (isToday) {
                  cellClass += " is-today";
                }
                return (
                  <div key={day} className={cellClass}>
                    {day}
                  </div>
                );
              })}
            </div>
          </div>

          {/* =========================
              LISTA DE EVENTOS
           ========================= */}

          <div className="calendar-sidebar">
            {monthEvents.length === 0 ? (
              <p className="no-events">{loadingEvents ? "Carregando eventos…" : "Sem eventos neste mês."}</p>
            ) : (
              monthEvents.map((event) => {
                const date = new Date(event.event_date + "T12:00:00");
                const eventId = event.id;
                const isHovered = hoveredEventId === eventId;
                return (
                  <div
                    key={eventId}
                    className="event-card event-card-main"
                    onMouseEnter={() => setHoveredEventId(eventId)}
                    onMouseLeave={() => setHoveredEventId(null)}
                  >
                    {isHovered && (
                      <button
                        type="button"
                        className="delete-event-btn"
                        onClick={() => setEventToDelete(event)}
                        title="Deletar evento"
                      >
                        ×
                      </button>
                    )}

                    {event.image_url && (
                      <img
                        src={event.image_url}
                        alt=""
                        className="event-image"
                      />
                    )}

                    <div className="event-label">
                      {event.type} – {String(date.getDate()).padStart(2, "0")}{" "}
                      {MONTHS_PT[date.getMonth()].slice(0, 3).toUpperCase()}
                      {event.time_start && ` às ${event.time_start}`}
                    </div>

                    <div className="event-title">{event.title}</div>

                    {event.description && (
                      <div className="event-subtitle">{event.description}</div>
                    )}

                    {event.creator_name && (
                      <div className="event-creator">
                        <b>{event.creator_name}</b>

                        {event.hash_code && <span>#{event.hash_code}</span>}

                        {event.responsible_names && (
                          <div>Resp: {event.responsible_names}</div>
                        )}
                      </div>
                    )}
                  </div>
                );
              })
            )}
          </div>
        </div>

        {/* =========================
            MODAL DE EXCLUSÃO
         ========================= */}

        {eventToDelete && (
          <div
            className="delete-modal-overlay"
            onClick={() => setEventToDelete(null)}
          >
            <div className="delete-modal" onClick={(e) => e.stopPropagation()}>
              <h3>Deletar Evento</h3>

              <p>
                Tem certeza que deseja deletar o evento{" "}
                <b>{eventToDelete.title}</b>
                ?
                <br />
                Esta ação não pode ser desfeita.
              </p>

              <div className="modal-actions">
                <button
                  type="button"
                  onClick={handleDeleteConfirm}
                  disabled={isDeleting}
                  className="confirm-delete-btn"
                >
                  {isDeleting ? "Deletando..." : "Deletar"}
                </button>

                <button
                  type="button"
                  onClick={() => setEventToDelete(null)}
                  disabled={isDeleting}
                  className="cancel-delete-btn"
                >
                  Cancelar
                </button>
              </div>
            </div>
          </div>
        )}
      </section>
    </>
  );
}
