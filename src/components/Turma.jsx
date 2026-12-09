import React from "react";
import SectionHeading from "./SectionHeading";
import "./Turma.css";
const studentImages = import.meta.glob("../assets/alunos/*.png", {
  eager: true,
  query: "?url",
  import: "default",
});
const destaqueImages = import.meta.glob("../assets/destaques/*.png", {
  eager: true,
  query: "?url",
  import: "default",
});
const pessoasData = [
  {
    id: 1,
    name: "ABEL",
    image: "/src/assets/alunos/ABEL(PIXEL).png",
    link: "https://abel1200.github.io/Portif-lio-Oficial/#projetos",
  },
  {
    id: 2,
    name: "ALBERTINO",
    image: "/src/assets/alunos/ALBERTINO(PIXEL).png",
    link: "https://github.com/Albertino5050/portifolio.git",
  },
  {
    id: 3,
    name: "ALLAN",
    image: "/src/assets/alunos/ALLAN(PIXEL).png",
    link: "https://www.linkedin.com/in/allan-de-souza-a47348455/",
  },
  {
    id: 4,
    name: "ANNA",
    image: "/src/assets/alunos/ANNA(PIXEL).png",
    link: "#",
  },
  {
    id: 5,
    name: "CARLOS",
    image: "/src/assets/alunos/CARLOS(PIXEL).png",
    link: "https://thecarloshenri.github.io/portifolio-carlos-/",
  },
  {
    id: 6,
    name: "DAVID",
    image: "/src/assets/alunos/DAVID(PIXEL).png",
    link: "https://dasousz.github.io/Meu-portif-lio-pessoal/",
  },
  {
    id: 7,
    name: "DELVAN",
    image: "/src/assets/alunos/DELVAN(PIXEL).png",
    link: "https://delvan7363.github.io/meuportfolio/",
  },
  {
    id: 8,
    name: "ENZO",
    image: "/src/assets/alunos/ENZO(PIXEL).png",
    link: "https://www.linkedin.com/in/enzo-anselmo-sousa-742152364/",
  },
  {
    id: 9,
    name: "FERNANDA",
    image: "/src/assets/alunos/FERNANDA(PIXEL).png",
    link: "src/Portfólios/Fernanda.html",
  },
  {
    id: 10,
    name: "GUILHERME",
    image: "/src/assets/alunos/GUILHERME(PIXEL).png",
    link: "https://www.linkedin.com/in/guilherme-d-santos-dantas-34aa1936b",
  },
  {
    id: 11,
    name: "JOÃO",
    image: "/src/assets/alunos/JOAO(PIXEL).png",
    link: "https://www.linkedin.com/in/jo%C3%A3o-pedro-da-silva-lima-b3b2b2334?utm_source=share_via&utm_content=profile&utm_medium=member_ios",
  },
  {
    id: 12,
    name: "JOICE",
    image: "/src/assets/alunos/JOICE(PIXEL).png",
    link: "#",
  },
  {
    id: 13,
    name: "LAURA",
    image: "/src/assets/alunos/LAURA(PIXEL).png",
    link: "https://melgesmoser.github.io/portifolio_LauraMelges/",
  },
  {
    id: 14,
    name: "LEONARDO A.",
    image: "/src/assets/alunos/LEONARDO-A(PIXEL).png",
    link: "https://www.linkedin.com/in/leonardo-de-araujo-borges-0603a6364?utm_source=share_via&utm_content=profile&utm_medium=member_android",
  },
  {
    id: 15,
    name: "LEONARDO V.",
    image: "/src/assets/alunos/LEONARDO-V(PIXEL).png",
    link: "#",
  },
  {
    id: 16,
    name: "LUANDER",
    image: "/src/assets/alunos/LUANDER(PIXEL).png",
    link: "https://www.linkedin.com/in/luander-c-9643b2454/",
  },
  {
    id: 17,
    name: "LUCAS",
    image: "/src/assets/alunos/LUCAS-D(PIXEL).png",
    link: "https://lucasgx1.github.io/LucasDias/Dias.dev-V8.-Parte4-Cyberpunk/Dias.dev-V8.5-Parte4-Cyberpunk/index.html",
  },
  {
    id: 18,
    name: "LUCCA",
    image: "/src/assets/alunos/LUCCA(PIXEL).png",
    link: "https://www.linkedin.com/in/lucca-albanez-3b0a1936b/",
  },
  {
    id: 19,
    name: "LUCCAS",
    image: "/src/assets/alunos/LUCCAS-Y(PIXEL).png",
    link: "https://www.linkedin.com/in/luccas-yoshio-batista-aoki-102a1a36b?utm_source=share_via&utm_content=profile&utm_medium=member_android",
  },
  {
    id: 20,
    name: "MARCELO",
    image: "/src/assets/alunos/MARCELO(PIXEL).png",
    link: "https://www.linkedin.com/in/marcelohumilde-undefined-bb6251455",
  },
  {
    id: 21,
    name: "MATEUS P.",
    image: "/src/assets/alunos/MATHEUS-P(PIXEL).png",
    link: "https://matheuspassiani11-afk.github.io/1/",
  },
  {
    id: 22,
    name: "MATEUS S.",
    image: "/src/assets/alunos/MATHEUS-S(PIXEL).png",
    link: "/src/Portfólios/portfolio_matheus.html",
  },
  {
    id: 23,
    name: "MAURICIO",
    image: "/src/assets/alunos/MAURÍCIO(PIXEL).png",
    link: "https://www.linkedin.com/in/mauricio-guilherme-327a1a36b?utm_source=share_via&utm_content=profile&utm_medium=member_android",
  },
  {
    id: 24,
    name: "MELISSA",
    image: "/src/assets/alunos/MELISSA-A(PIXEL).png",
    link: "#",
  },
  {
    id: 25,
    name: "MELYSSA",
    image: "/src/assets/alunos/MELYSSA-M(PIXEL).png",
    link: "https://melsamont.github.io/portfolio_Mel/",
  },
  {
    id: 26,
    name: "RICARDO",
    image: "/src/assets/alunos/RICARDO(PIXEL).png",
    link: "https://ricardoafonso863.github.io/Portif-lio/",
  },
  {
    id: 27,
    name: "RODRIGO",
    image: "/src/assets/alunos/RODRIGO(PIXEL).png",
    link: "#",
  },
  {
    id: 28,
    name: "THEO",
    image: "/src/assets/alunos/THEO(PIXEL).png",
    link: "https://www.linkedin.com/in/th%C3%A9o-henrique-ferreira-de-souza-791271356/?lipi=urn%3Ali%3Apage%3Ap_mwlite_feed%3B4NdhwxXgRIGuBM8qqQwVKQ%3D%3D",
  },
  {
    id: 29,
    name: "THIAGO L.",
    image: "/src/assets/alunos/THIAGO-L(PIXEL).png",
    link: "#",
  },
  {
    id: 30,
    name: "THIAGO P.",
    image: "/src/assets/alunos/THIAGO-P(PIXEL).png",
    link: "https://www.linkedin.com/in/thiago-undefined-591344455?utm_source=share_via&utm_content=profile&utm_medium=member_android",
  },
];
const normalizeName = (name) => name
  .normalize("NFD")
  .replace(/[\u0300-\u036f]/g, "")
  .toUpperCase()
  .trim();

const destaques = [
  {
    id: "paula",
    name: "PAULA",
    image: "../assets/destaques/PAULA.png",
    objectPosition: "50% 28%",
  },
  {
    id: "willians",
    name: "WILLIANS",
    image: "../assets/destaques/WILLIANS.png",
    objectPosition: "50% 30%",
  },
  {
    id: "patrick",
    name: "PATRICK",
    image: "../assets/destaques/PATRICK.png",
    objectPosition: "50% 25%",
  },
].map((pessoa) => ({
  ...pessoa,
  imageUrl: destaqueImages[pessoa.image],
  featured: true,
}));

const destaqueNames = new Set(destaques.map(({ name }) => normalizeName(name)));
const turmaAnimada = pessoasData.filter(
  ({ name }) => !destaqueNames.has(normalizeName(name)),
);

const Pessoa = ({ pessoa }) => {
  return (
    <a
      href={pessoa.link}
      className={`turma-card${pessoa.featured ? " turma-card-destaque" : ""}`}
      target="_blank"
      rel="noopener noreferrer"
    >
      <div className="turma-avatar-container">
        <img
          src={pessoa.imageUrl || studentImages[pessoa.image.replace("/src/", "../")]}
          alt={pessoa.name}
          className="turma-avatar"
          style={pessoa.objectPosition ? { objectPosition: pessoa.objectPosition } : undefined}
          loading="lazy"
        />
      </div>
      <span className="turma-nome"> {pessoa.name} </span>
    </a>
  );
};
const Turma = ({ mode = "dark" }) => {
  return (
    <section className={`turma-section ${mode}`}>
      <SectionHeading kicker="Quem somos" title="Turma" description="Conheça quem faz parte do 3º DS." />

      {/* 3 PESSOAS FIXAS */}
      <div className="turma-destaques">
        {destaques.map((pessoa) => (
          <Pessoa key={pessoa.id} pessoa={pessoa} />
        ))}
      </div>

      {/* PRIMEIRA LINHA - DIREITA PARA ESQUERDA */}
      <div className="turma-carousel">
        <div className="turma-track turma-track-left">
          {turmaAnimada.map((pessoa) => (
            <Pessoa key={`left-${pessoa.id}`} pessoa={pessoa} />
          ))}
          {turmaAnimada.map((pessoa) => (
            <Pessoa key={`left-clone-${pessoa.id}`} pessoa={pessoa} />
          ))}
        </div>
      </div>

      {/* SEGUNDA LINHA - ESQUERDA PARA DIREITA */}
      <div className="turma-carousel">
        <div className="turma-track turma-track-right">
          {turmaAnimada.map((pessoa) => (
            <Pessoa key={`right-${pessoa.id}`} pessoa={pessoa} />
          ))}
          {turmaAnimada.map((pessoa) => (
            <Pessoa key={`right-clone-${pessoa.id}`} pessoa={pessoa} />
          ))}
        </div>
      </div>
    </section>
  );
};
export default Turma;
