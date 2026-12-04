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
    link: "#",
  },
  {
    id: 2,
    name: "ALBERTINO",
    image: "/src/assets/alunos/ALBERTINO(PIXEL).png",
    link: "#",
  },
  {
    id: 3,
    name: "ALLAN",
    image: "/src/assets/alunos/ALLAN(PIXEL).png",
    link: "#",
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
    link: "#",
  },
  {
    id: 6,
    name: "DAVID",
    image: "/src/assets/alunos/DAVID(PIXEL).png",
    link: "#",
  },
  {
    id: 7,
    name: "DEOVAN",
    image: "/src/assets/alunos/DELVAN(PIXEL).png",
    link: "#",
  },
  {
    id: 8,
    name: "ENZO",
    image: "/src/assets/alunos/ENZO(PIXEL).png",
    link: "#",
  },
  {
    id: 9,
    name: "FERNANDA",
    image: "/src/assets/alunos/FERNANDA(PIXEL).png",
    link: "#",
  },
  {
    id: 10,
    name: "GUILHERME",
    image: "/src/assets/alunos/GUILHERME(PIXEL).png",
    link: "#",
  },
  {
    id: 11,
    name: "JOÃO",
    image: "/src/assets/alunos/JOAO(PIXEL).png",
    link: "#",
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
    link: "#",
  },
  {
    id: 14,
    name: "LEONARDO A.",
    image: "/src/assets/alunos/LEONARDO-A(PIXEL).png",
    link: "#",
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
    link: "#",
  },
  {
    id: 17,
    name: "LUCAS",
    image: "/src/assets/alunos/LUCAS-D(PIXEL).png",
    link: "#",
  },
  {
    id: 18,
    name: "LUCCA",
    image: "/src/assets/alunos/LUCCA(PIXEL).png",
    link: "#",
  },
  {
    id: 19,
    name: "LUCCAS",
    image: "/src/assets/alunos/LUCCAS-Y(PIXEL).png",
    link: "#",
  },
  {
    id: 20,
    name: "MARCELO",
    image: "/src/assets/alunos/MARCELO(PIXEL).png",
    link: "#",
  },
  {
    id: 21,
    name: "MATEUS P.",
    image: "/src/assets/alunos/MATHEUS-P(PIXEL).png",
    link: "#",
  },
  {
    id: 22,
    name: "MATEUS S.",
    image: "/src/assets/alunos/MATHEUS-S(PIXEL).png",
    link: "#",
  },
  {
    id: 23,
    name: "MAURICIO",
    image: "/src/assets/alunos/MAURÍCIO(PIXEL).png",
    link: "#",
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
    link: "#",
  },
  {
    id: 26,
    name: "RICARDO",
    image: "/src/assets/alunos/RICARDO(PIXEL).png",
    link: "#",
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
    link: "#",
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
    link: "#",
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
