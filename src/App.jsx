import { useState, useEffect } from "react";
import { MotionConfig, motion } from "framer-motion";
import Navbar from "./components/Navbar";
import Avisos from "./components/Avisos";
import Eventos from "./components/Eventos";
import Turma from "./components/Turma";
import CalendarioSection from "./components/CalendarioSection";
import GradeSection from "./components/GradeSection";
import SubjectPage from "./components/SubjectPage";
import Footer from "./components/Footer";
import { subjects } from "./subjects";
import "./App.css";
import threeDark from "./assets/3-dark.png";
import pantherDark from "./assets/panther-dark.png";
import threeLight from "./assets/3-light.png";
import pantherLight from "./assets/panther-light.png";
function App() {
  const [googleEvents, setGoogleEvents] = useState(null);
  const [todayGoogleEvents, setTodayGoogleEvents] = useState(null);
  const [darkMode, setDarkMode] = useState(() => {
    try {
      return localStorage.getItem("3ds-theme") !== "light";
    } catch {
      return true;
    }
  });
  const [hash, setHash] = useState(window.location.hash);
  const isSubjectPage = hash.startsWith("#/materias/");
  const subject = subjects.find((item) => `#/materias/${item.id}` === hash);
  useEffect(() => {
    const onHashChange = () => setHash(window.location.hash);
    window.addEventListener("hashchange", onHashChange);
    return () => window.removeEventListener("hashchange", onHashChange);
  }, []);
  useEffect(() => {
    document.body.classList.toggle("dark", darkMode);
    document.body.classList.toggle("light", !darkMode);
    try {
      localStorage.setItem("3ds-theme", darkMode ? "dark" : "light");
    } catch {
      /* Theme still works without storage. */
    }
  }, [darkMode]);
  useEffect(() => {
    document.title = isSubjectPage
      ? `${subject?.short || "Matéria não encontrada"} | 3º DS`
      : "3º DS | Desenvolvimento de Sistemas";
    if (isSubjectPage) {
      window.scrollTo(0, 0);
      document.getElementById("subject-title")?.focus({
        preventScroll: true,
      });
    } else {
      document.getElementById(hash.slice(1) || "inicio")?.scrollIntoView();
    }
  }, [hash, isSubjectPage, subject]);
  return (
    <MotionConfig reducedMotion="user">
      <div id="inicio" className={darkMode ? "app dark" : "app light"}>
      <Navbar darkMode={darkMode} setDarkMode={setDarkMode} />
      {/* Keep the home mounted so calendar entries survive subject navigation. */}
      <main hidden={isSubjectPage}>
        <div className="hero">
          {[{
            src: darkMode ? threeDark : threeLight,
            alt: "3º DS",
          }, {
            src: darkMode ? pantherDark : pantherLight,
            alt: "Pantera, mascote da turma",
          }].map((image, index) => (
            <motion.img
              key={image.alt}
              src={image.src}
              alt={image.alt}
              className="hero-img"
              initial={{ opacity: 0, y: 18, scale: 0.97 }}
              animate={{ opacity: 1, y: 0, scale: 1 }}
              transition={{ duration: 0.75, delay: index * 0.14, ease: "easeOut" }}
            />
          ))}
        </div>
        <Avisos darkMode={darkMode} events={todayGoogleEvents} connected={todayGoogleEvents !== null} />
        <div id="turma">
          <Turma mode={darkMode ? "dark" : "light"} />
        </div>
        <Eventos darkMode={darkMode} events={googleEvents} connected={googleEvents !== null} />
        <div id="calendario">
          <CalendarioSection
            darkMode={darkMode}
            onUpcomingEventsChange={setGoogleEvents}
            onTodayEventsChange={setTodayGoogleEvents}
          />
        </div>
        <GradeSection darkMode={darkMode} />
      </main>
      {isSubjectPage && <SubjectPage subject={subject} />}
      <Footer />
      </div>
    </MotionConfig>
  );
}
export default App;
