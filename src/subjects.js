export const subjects = [
  {
    id: "inteligencia-artificial",
    short: "Inteligência Artificial",
    icon: "IA",
    name: "Inteligência Artificial",
    teacher: "Prof. Patrick Faustini",
    description:
      "Dos dados às ideias: desenvolva soluções com inteligência artificial.",
    terms: [
      {
        title: "Entender, explorar e preparar",
        topics: [
          "Evolução da inteligência artificial: de 1950 aos dias atuais.",
          "Aplicações práticas de IA generativa e o ChatGPT como exemplo.",
          "Pipeline de aprendizado de máquina: dataset, modelo e métricas.",
          "Qualidade e rotulagem (labeling) dos dados; seleção e criação de features.",
        ],
      },
      {
        title: "Criar soluções com IA",
        topics: [
          "Fundamentos de IA generativa e uso de ferramentas e APIs.",
          "Automação de processos e soluções em linguagem natural.",
          "Aprendizado de máquina e personalização de conteúdo.",
          "Integração de sistemas e avaliação técnica de aplicações baseadas em IA.",
        ],
      },
    ],
  },
  {
    id: "banco-de-dados",
    short: "Banco de Dados",
    icon: "BD",
    name: "Modelagem e Desenvolvimento de Banco de Dados",
    teacher: "Prof. Patrick Faustini",
    description:
      "Transforme requisitos em informações organizadas e bancos de dados confiáveis.",
    terms: [
      {
        title: "Modelar, consultar e proteger",
        topics: [
          "SGBDs relacionais, Modelo Entidade-Relacionamento (MER) e normalização.",
          "SQL básico: chaves, índices, transações e vistas (views).",
          "Agregações, junções, subconsultas, funções de janela e CTEs.",
          "UNION e CASE; diferenças entre DDL e DML.",
          "Backup, segurança e migração de dados.",
        ],
      },
      {
        title: "Dos requisitos à implementação",
        topics: [
          "Levantamento e dimensionamento de requisitos.",
          "Modelagem e desenvolvimento de bancos de dados alinhados ao projeto.",
          "Desenvolvimento e manutenção de sistemas com técnicas, métodos, ferramentas e linguagens de programação.",
        ],
      },
    ],
  },
  {
    id: "versionamento",
    short: "Versionamento e Mensageria",
    icon: "Git",
    name: "Versionamento de Código e Sistemas de Mensageria",
    teacher: "Profa. Paula Cristina",
    description:
      "Colabore no código e conecte aplicações por meio de mensagens.",
    terms: [
      {
        title: "Colaboração e comunicação",
        topics: [
          "Git básico: repositórios, commits e histórico.",
          "Branches e fluxos de trabalho: Git Flow e Trunk Based Development.",
          "Colaboração remota com Pull Requests e Code Review.",
          "Tags e versionamento semântico.",
          "Fundamentos de mensageria: filas, tópicos, RabbitMQ, Amazon SQS e Apache Kafka.",
        ],
      },
      {
        title: "Arquiteturas e práticas avançadas",
        topics: [
          "Aprofundamento em RabbitMQ, Amazon Simple Queue Service (SQS) e Apache Kafka.",
          "Arquitetura de mensageria, ferramentas de apoio e práticas avançadas.",
          "Inteligência artificial e ChatGPT como exemplo de IA generativa.",
          "Personalização de mídias com recursos de inteligência artificial.",
        ],
      },
    ],
  },
  {
    id: "front-end",
    short: "Programação Front-End",
    icon: "</>",
    name: "Programação Front-End",
    teacher: "Profa. Paula Cristina",
    description:
      "Crie interfaces acessíveis, responsivas e conectadas a serviços externos.",
    terms: [
      {
        title: "Interfaces além do visual",
        topics: [
          "Estilização avançada e performance de páginas web.",
          "Animações e pré-processadores CSS: SASS e LESS.",
          "Integração com APIs externas e comunicação em tempo real com WebSockets.",
          "Integração e entrega contínuas (CI/CD) e testes automatizados.",
          "Técnicas avançadas de CSS, mobile-first e acessibilidade.",
        ],
      },
      {
        title: "Integrar e entregar",
        topics: [
          "Integração de interfaces com serviços externos.",
          "Esteiras de entrega para publicação das aplicações.",
          "Aprimoramento da estilização e uso de ferramentas de desenvolvimento.",
          "Análise e melhoria da performance das páginas.",
        ],
      },
    ],
  },
  {
    id: "back-end",
    short: "Programação Back-End",
    icon: "{ }",
    name: "Programação Back-End",
    teacher: "Prof. Willians Ramos",
    description:
      "Construa a lógica, os serviços e a segurança por trás das aplicações.",
    terms: [
      {
        title: "Serviços seguros e escaláveis",
        topics: [
          "Servidores web, APIs e segurança de aplicações.",
          "CORS, autenticação e identificação de vulnerabilidades.",
          "Frameworks back-end: Express e Django.",
          "Microsserviços, mensageria e arquitetura serverless.",
          "Monitoramento de aplicações e serviços.",
        ],
      },
      {
        title: "Conectar e consolidar",
        topics: [
          "Desenvolvimento com frameworks back-end.",
          "Integração com serviços externos.",
          "Consolidação dos conceitos de servidores web e APIs.",
          "Aplicação de práticas de segurança nas aplicações.",
        ],
      },
    ],
  },
  {
    id: "mobile",
    short: "Programação Mobile",
    icon: "App",
    name: "Programação Mobile",
    teacher: "Prof. Willians",
    description:
      "Leve ideias para dispositivos móveis com foco na experiência de quem usa.",
    terms: [
      {
        title: "Experiências móveis conectadas",
        topics: [
          "Interfaces com componentes avançados, acessibilidade e usabilidade.",
          "Armazenamento de dados, repositórios e bancos de dados avançados.",
          "Integração com serviços de terceiros e armazenamento em nuvem.",
          "Experiência do usuário (UX) em aplicativos móveis.",
        ],
      },
      {
        title: "Do negócio ao aplicativo",
        topics: [
          "Levantamento e dimensionamento de requisitos de software.",
          "Análise de requisitos do negócio e sua tradução em funcionalidades.",
          "Desenvolvimento back-end, front-end e full stack integrado à programação mobile.",
          "Aplicação de técnicas, métodos, ferramentas e linguagens de programação.",
          "Documentação dos sistemas e das soluções desenvolvidas.",
        ],
      },
    ],
  },
  {
    id: "projeto-multidisciplinar",
    short: "Projeto Multidisciplinar",
    icon: "MVP",
    name: "Projeto Multidisciplinar",
    teacher: "Profa. Paula Cristina",
    description:
      "Una os conhecimentos do curso para desenvolver e apresentar uma solução.",
    terms: [
      {
        title: "Evoluir o MVP",
        topics: [
          "Execução, acompanhamento e avaliação do Produto Mínimo Viável (MVP), parte 2.",
          "Sustentabilidade e inovação aplicadas ao projeto.",
          "Práticas inovadoras de gestão de projetos.",
          "Refinamento da solução e implementação de melhorias.",
          "Avaliação final do MVP.",
        ],
      },
      {
        title: "Apresentar e compartilhar",
        topics: [
          "Execução e acompanhamento das etapas finais do projeto.",
          "Avaliação da solução e dos resultados alcançados.",
          "Divulgação do projeto.",
          "Preparação e apresentação do trabalho desenvolvido.",
        ],
      },
    ],
  },
];
