import { subjects } from "../subjects";
import "./GradeSection.css";
export default function SubjectPage({ subject }) {
  if (!subject)
    return (
      <main className="subject-page">
        <a className="back-link" href="#materias">
          ← Voltar às matérias
        </a>
        <h1>Matéria não encontrada</h1>
        <p>Escolha uma disciplina na grade curricular.</p>
      </main>
    );
  return (
    <main className="subject-page">
      <a className="back-link" href="#materias">
        ← Voltar às matérias
      </a>
      <header className="subject-header">
        <p className="eyebrow">3º DS · PLANO DE ESTUDOS</p>
        <span className="subject-icon" aria-hidden="true">
          {subject.icon}
        </span>
        <h1 tabIndex={-1} id="subject-title">
          {subject.name}
        </h1>
        <p className="subject-description">{subject.description}</p>
        <p className="teacher-name">{subject.teacher}</p>
      </header>
      <div className="term-grid">
        {subject.terms.map((term, index) => (
          <section
            className="term-card"
            key={term.title}
            aria-labelledby={`term-${index}`}
          >
            <span className="term-label">{index + 3}º Bimestre</span>
            <h2 id={`term-${index}`}>{term.title}</h2>
            <ul>
              {term.topics.map((topic) => (
                <li key={topic}>{topic}</li>
              ))}
            </ul>
          </section>
        ))}
      </div>
      <nav className="other-subjects" aria-label="Outras matérias">
        <p>Continue explorando</p>
        <div>
          {subjects
            .filter((item) => item.id !== subject.id)
            .map((item) => (
              <a href={`#/materias/${item.id}`} key={item.id}>
                {item.short} <span aria-hidden="true">↗</span>
              </a>
            ))}
        </div>
      </nav>
    </main>
  );
}
