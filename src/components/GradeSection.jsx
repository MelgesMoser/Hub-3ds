import "./GradeSection.css";
import { subjects } from "../subjects";
import SectionHeading from "./SectionHeading";
export default function GradeSection({ darkMode }) {
  return (
    <section
      id="materias"
      className={`grade-section ${darkMode ? "dark" : "light"}`}
    >
      <SectionHeading kicker="Conhecimento que vira projeto" title="Grade Curricular" description="Explore as matérias e descubra o que vamos aprender no 3º e no 4º bimestre." />
      <div className="subject-grid">
        {subjects.map((subject, index) => (
          <a
            key={subject.id}
            className="subject-card"
            href={`#/materias/${subject.id}`}
          >
            <div className="subject-card-top">
              <span className="subject-icon">{subject.icon}</span>
              <span className="subject-number">0{index + 1}</span>
            </div>
            <h3>{subject.short}</h3>
            <p>{subject.description}</p>
            <span className="subject-card-link">
              Explorar matéria <span aria-hidden="true">↗</span>
            </span>
          </a>
        ))}
      </div>
    </section>
  );
}
