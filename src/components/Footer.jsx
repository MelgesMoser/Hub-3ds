import "./Footer.css";
import SectionHeading from "./SectionHeading";

export default function Footer() {
  return (
    <footer className="contact-footer" id="contato">
      <div className="contact-shell">
        <div className="contact-glass">
          <span className="contact-mark" aria-hidden="true">3º</span>
          <SectionHeading
            kicker="3º DS · Desenvolvimento de Sistemas"
            title="Ideias que viram projetos."
            description="Acompanhe a turma, descubra o que vem por aí e faça parte da nossa jornada em Desenvolvimento de Sistemas."
          />
          <a className="contact-cta" href="#eventos">
            Ver próximos eventos <span aria-hidden="true">↗</span>
          </a>
          <span className="contact-motto">Aprender <i>·</i> criar <i>·</i> compartilhar</span>
        </div>
      </div>
      <div className="footer-bottom">
        <a className="logo" href="#inicio">3º DS</a>
        <p>Desenvolvimento de Sistemas</p>
        <a href="#inicio">Voltar ao início ↑</a>
      </div>
    </footer>
  );
}
